#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdlib>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Mask=uint64_t;
using Clock=chrono::steady_clock;
constexpr int N=51, K=12;
constexpr Mask ALL=(Mask(1)<<N)-1;
using Pair=array<int,2>;
Pair lefts[N],rights[N];
int margin[K][K],leftColor[2],rightColor[2],focus,limit;
Mask at[K],both[1<<K];
int path[N];
bool profile=false;
long long nanos[4]{}, calls[4]{};
struct Timer{
    Clock::time_point stamp;
    int stage=0;
    bool enabled;
    explicit Timer(bool on):enabled(on){if(enabled)stamp=Clock::now();}
    void finish(){
        if(enabled){
            auto next=Clock::now();
            nanos[stage]+=chrono::duration_cast<chrono::nanoseconds>(next-stamp).count();
            ++calls[stage];stamp=next;
        }
        ++stage;
    }
    ~Timer(){finish();}
};
struct Level {
    long long count[6]{}, hash=0;
    vector<int> sample[6];
};
Level level[N+1];
int low(Mask m){return __builtin_ctzll(m);}
int pc(Mask m){return __builtin_popcountll(m);}
Mask bit(int j){return Mask(1)<<j;}

bool augment(int i,const vector<Mask>& domains,vector<int>& owner,Mask& visited){
    Mask opts=domains[i]&~visited;
    while(opts){
        int j=low(opts);opts&=opts-1;
        if(visited&bit(j)) continue;
        visited|=bit(j);
        if(owner[j]<0 || augment(owner[j],domains,owner,visited)){
            owner[j]=i;
            return true;
        }
    }
    return false;
}
bool matching(const vector<Mask>& domains){
    vector<int> owner(N,-1),pending;
    Mask used=0;
    for(int i=0;i<int(domains.size());++i){
        if(!domains[i])return false;
        Mask free=domains[i]&~used;
        if(free){int j=low(free);owner[j]=i;used|=bit(j);}
        else pending.push_back(i);
    }
    for(int i:pending){Mask seen=0;if(!augment(i,domains,owner,seen))return false;}
    return true;
}
bool specials(int allow[K]){
    for(int c=0;c<2;++c){
        vector<Mask> sets;
        for(int a=0;a<K;++a)if(leftColor[c]&(1<<a))
            sets.push_back(allow[a]&rightColor[c]);
        if(!matching(sets))return false;
    }
    return true;
}
bool localstar(vector<Mask>& sets,int k,Mask used,int need[K],int pos){
    if(k==int(sets.size())){
        vector<Mask> slots;
        int n=0;
        for(int b=0;b<K;++b)for(int t=0;t<need[b];++t){
            Mask colors=0;
            for(int c=0;c<2;++c)
                if((leftColor[c]&(1<<focus))&&(rightColor[c]&(1<<b)))colors|=bit(c);
            slots.push_back(colors);++n;
        }
        return n==int(bool(leftColor[0]&(1<<focus)))+int(bool(leftColor[1]&(1<<focus))) && matching(slots);
    }
    int chosen=k;Mask options=0;int minsize=N+1;
    for(int p=k;p<int(sets.size());++p){
        Mask current=sets[p]&~used&both[pos];
        if(!current)return false;
        if(pc(current)<minsize){chosen=p;options=current;minsize=pc(current);}
    }
    swap(sets[k],sets[chosen]);
    bool ok=false;
    while(options && !ok){
        int j=low(options);options&=options-1;
        auto [b,d]=rights[j];int next=pos;
        if(--need[b]==0)next^=1<<b;
        if(--need[d]==0)next^=1<<d;
        ok=localstar(sets,k+1,used|bit(j),need,next);
        ++need[b];++need[d];
    }
    swap(sets[k],sets[chosen]);return ok;
}
// Codes 0 exhausted margin, 1 ordinary matching, 2 capacity,
// 3 colored matchings, 4 exact focused star, 5 survives.
int classify(int depth,Mask used){
    Timer timer(profile && depth==limit);
    int allow[K]{};
    for(int a=0;a<K;++a)for(int b=0;b<K;++b)if(margin[a][b])allow[a]|=1<<b;
    vector<Mask> domains,star;
    for(int i=depth;i<N;++i){
        auto [a,c]=lefts[i];
        Mask opts=both[allow[a]&allow[c]]&~used;
        domains.push_back(opts);
        if(a==focus||c==focus)star.push_back(opts);
    }
    if(!matching(domains))return 1;
    timer.finish();
    for(int b=0;b<K;++b){
        int special=0;
        for(int c=0;c<2;++c)
            special+=bool(leftColor[c]&(1<<focus))&&bool(rightColor[c]&(1<<b));
        int must=margin[focus][b]-special;
        if(must<=0)continue;
        int available=0;Mask images=0;
        for(Mask opts:star)if(opts&at[b]){++available;images|=opts&at[b];}
        if(min(available,pc(images))<must)return 2;
    }
    timer.finish();
    if(!specials(allow))return 3;
    timer.finish();
    if(star.size()<=5){
        int need[K];copy(margin[focus],margin[focus]+K,need);
        if(!localstar(star,0,0,need,allow[focus]))return 4;
    }
    return 5;
}
void change(int depth,int j,int delta){
    for(int a:lefts[depth])for(int b:rights[j])margin[a][b]+=delta;
}
bool possible(int depth,int j){
    for(int a:lefts[depth])for(int b:rights[j])if(margin[a][b]<=0)return false;
    return true;
}
// Fix color 0. What remains is forced for color 1. Parallel units of
// the same margin cell are indistinguishable.
long long leaves=0;
long long layers(int rows,int images){
    if(!rows){
        if(images)return 0;
        int col[K]{};
        for(int a=0;a<K;++a){
            int sum=0;
            for(int b=0;b<K;++b){sum+=margin[a][b];col[b]+=margin[a][b];}
            if(sum!=int(bool(leftColor[1]&(1<<a))))return 0;
        }
        for(int b=0;b<K;++b)if(col[b]!=int(bool(rightColor[1]&(1<<b))))return 0;
        return 1;
    }
    int a=__builtin_ctz(rows);
    long long total=0;
    for(int b=0;b<K;++b)if((images&(1<<b)) && margin[a][b]){
        --margin[a][b];
        total+=layers(rows^(1<<a),images^(1<<b));
        ++margin[a][b];
    }
    return total;
}
void walk(int depth,Mask used){
    if(depth==N){leaves+=layers(leftColor[0],rightColor[0]);return;}
    if(depth==limit)return;
    Mask free=ALL&~used;
    while(free){
        int j=low(free);free&=free-1;
        int code=0;path[depth]=j;
        bool valid=possible(depth,j);
        if(valid){
            change(depth,j,-1);
            code=classify(depth+1,used|bit(j));
        }
        auto& row=level[depth+1];row.count[code]++;
        if(row.sample[code].empty())row.sample[code]=vector<int>(path,path+depth+1);
        if(code==5){
            uint64_t val=0;
            for(int p=0;p<=depth;++p)val=(val*53+path[p]+1)%1000000007;
            row.hash=(row.hash+val)%1000000007;
            walk(depth+1,used|bit(j));
        }
        if(valid)change(depth,j,1);
    }
}
int main(int argc,char**argv){
    if(argc<3)return 2;
    ifstream in(argv[1]);in>>focus;
    for(auto& p:lefts)in>>p[0]>>p[1];
    for(auto& p:rights)in>>p[0]>>p[1];
    for(auto& row:margin)for(int& x:row)in>>x;
    for(int& x:leftColor)in>>x;
    for(int& x:rightColor)in>>x;
    if(!in)return 3;
    for(int j=0;j<N;++j){
        auto [b,d]=rights[j];at[b]|=bit(j);at[d]|=bit(j);
        for(int s=0;s<(1<<K);++s)if((s&(1<<b))&&(s&(1<<d)))both[s]|=bit(j);
    }
    profile=getenv("ROOT1_PROFILE")!=nullptr;
    limit=stoi(argv[2]);Mask used=0;int start=0;
    for(int k=3;k<argc;++k){
        int j=stoi(argv[k]);
        if(j<0||j>=N||(used&bit(j))||!possible(start,j))return 4;
        path[start]=j;change(start,j,-1);used|=bit(j);++start;
        if(classify(start,used)!=5)return 5;
    }
    auto begin=Clock::now();
    walk(start,used);
    for(int d=start+1;d<=limit;++d){
        cout<<d;
        for(auto c:level[d].count)cout<<" "<<c;
        cout<<" "<<level[d].hash<<"\n";
        for(int c=0;c<6;++c)if(!level[d].sample[c].empty()){
            cout<<"example "<<d<<" "<<c;
            for(int j:level[d].sample[c])cout<<" "<<j;
            cout<<"\n";
        }
    }
    if(limit==N)cout<<"layers "<<leaves<<"\n";
    if(profile)for(int i=0;i<4;++i)cout<<"cost "<<i<<" "<<calls[i]<<" "<<nanos[i]<<"\n";
    cout<<"seconds "<<chrono::duration<double>(Clock::now()-begin).count()<<"\n";
    return 0;
}
