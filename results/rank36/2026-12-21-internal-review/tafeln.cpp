// C++20. Catalogue of all graphs on Z of fixed sorted degree, plus independent H/Z census.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
using Col=array<uint8_t,11>;
using Row=array<uint16_t,8>;
int pc(int m){return __builtin_popcount(m);}
int low(int x){return __builtin_ctz(x);}
struct Bits {
    U v[16]={};
    void set(int i){assert(i<1024);v[i/64]|=U(1)<<(i%64);}
};
struct Library {
    int n=0,nw=0,k=0;
    int a[11]={},d[11]={},r[11]={};
    Bits pairs[11][11][2],trip[11][11][11],all;
    void rec(int i){
        while(i<n&&!r[i])++i;
        if(i==n){
            all.set(k);
            for(int x=0;x<n;x++)for(int y=0;y<x;y++){
                int c=pc(a[x]&a[y])+((a[x]>>y)&1);
                assert(c<=2);
                for(int b=0;b<c;b++)pairs[x][y][b].set(k);
                for(int z=0;z<y;z++){
                    int e=((a[x]>>y)&1)+((a[x]>>z)&1)+((a[y]>>z)&1);
                    if(e>=2 || (a[x]&a[y]&a[z]))trip[x][y][z].set(k);
                }
            }
            k++;return;
        }
        // Choose a subset of later free vertices of size r[i].
        int m=0;
        for(int j=i+1;j<n;j++)
            if(r[j] && !(a[i]&a[j]) && (max(d[i],d[j])!=3||min(d[i],d[j])==1))m|=1<<j;
        for(int t=m;t;t=(t-1)&m)if(pc(t)==r[i]){
            int b=t;
            while(b){int j=low(b);b&=b-1;r[j]--;a[j]|=1<<i;}
            a[i]|=t;rec(i+1);a[i]^=t;
            b=t;
            while(b){int j=low(b);b&=b-1;r[j]++;a[j]^=1<<i;}
        }
    }
    void init(int id){
        for(int deg=3;deg;deg--){
            int cnt=(id>>(deg*4-4))&15;
            while(cnt--){r[n]=d[n]=deg;n++;}
        }
        rec(0);nw=(k+63)/64;assert(k<=1024);
    }
    // A triple of columns with a common bit cannot be a centre and two
    // neighbours, or the three leaves of a star.
    int count(const int* x, U &sig)const{
        Bits q=all;
        auto cut=[&](const Bits &v){
            for(int l=0;l<nw;l++)q.v[l]&=~v.v[l];
        };
        for(int i=1;i<n;i++)for(int j=0;j<i;j++){
            int u=x[i]&x[j];if(!u)continue;
            int c=pc(u);assert(c<=2);
            cut(pairs[i][j][2-c]);
            for(int h=0;h<j;h++)if(u&x[h])cut(trip[i][j][h]);
        }
        int val=0;
        sig=0;
        for(int i=0;i<nw;i++){
            val+=__builtin_popcountll(q.v[i]);
            sig=(sig^q.v[i])*1099511628211ULL;
        }
        return val;
    }
};
map<int,Library> recipes;
struct Prefix{
    int f,i,t;
    bool early;
    vector<array<unsigned char,256>> actions;
    long long reps=0,graphs=0,raw=0,lab=0;
    U check=0;
    bool use(const Col& c,int &mult)const{
        int fixed=1;
        for(auto &g:actions){
            Col w;
            for(int j=0;j<11;j++)w[j]=g[c[j]];
            sort(w.begin(),w.end());
            if(w<c)return false;
            fixed+=(w==c);
        }
        assert((actions.size()+1)%fixed==0);
        mult=(actions.size()+1)/fixed;
        return true;
    }
};
vector<Prefix> P[86];
int weight[86][8][8];
using Mask=bitset<330>;
Mask filters[2048][3],tieset[1024],includeAll[2048];
vector<int> choices;
struct Builder {
    int id,seq[8],cap[8][8];
    Row rows{};
    int n=0,ok=0,start=0;
    ofstream bin,stats;
    void finish(){
        for(auto &p:P[id]){
            if(!p.early)stats<<p.f<<" "<<p.i<<" "<<id<<" "<<start<<" "<<n<<" "<<ok<<" "<<p.reps<<" "<<p.graphs<<" "<<p.raw<<" "<<p.lab<<" "<<p.check<<"\n";
            p.reps=p.graphs=p.raw=p.lab=p.check=0;
        }
        start=n;ok=0;
    }
    void accept(){
        bin.write((char*)rows.data(),16);
        ++n;
        Col c{};
        for(int i=0;i<8;i++)for(int r=rows[i];r;r&=r-1)c[low(r)]|=1<<i;
        int x[11],off[4]={},deg[11],h=0,wedges=0;
        for(int i=0;i<11;i++){
            int d=pc(c[i])-2;
            assert(d>=0&&d<=3);
            deg[i]=d;h+=d?1<<((d-1)*4):0;wedges+=d*(d-1)/2;
        }
        if(wedges<=9){
            ++ok;
            off[2]=(h>>8);off[1]=off[2]+((h>>4)&15);
            for(int j=0;j<11;j++)if(deg[j])x[off[deg[j]]++]=c[j];
            U sig;
            int num=recipes.at(h).count(x,sig);
            sort(c.begin(),c.end());
            for(auto &p:P[id]){
                int mult=1;
                if(!p.early&&p.use(c,mult)){
                    p.reps++;p.graphs+=num;p.raw+=mult;p.lab+=num*mult;
                    p.check=(p.check+sig+n)*0x9e3779b97f4a7c15ULL;
                }
            }
        }
        if(n%4096==0)finish();
    }
    void dfs(int pos,int tied,int none,int once,int twice,int thrice,int four,int full,Mask allowed){
        if(pos==8){assert(!none&&!once);accept();return;}
        int need=pos<6?0:(pos==6?none:(none|once));
        Mask candidates=allowed & includeAll[need] & tieset[tied] & filters[full][0];
        for(int j=0;j<pos;j++)candidates &= filters[rows[seq[j]]][cap[seq[pos]][seq[j]]];
        for(size_t u=candidates._Find_first();u<candidates.size();u=candidates._Find_next(u)){
            int a=choices[u];
            int e=none&~a,b=(once&~a)|(none&a);
            if(2*pc(e)+pc(b)>4*(7-pos))continue;
            Mask next=allowed;
            for(int j=0;j<pos;j++){
                int t=a&rows[seq[j]];
                if(pc(t)==2)next&=filters[t][1];
            }
            rows[seq[pos]]=a;
            dfs(pos+1,tied&~(a^(a>>1)),e,b,(twice&~a)|(once&a),(thrice&~a)|(twice&a),
                (four&~a)|(thrice&a),full|(four&a),next);
        }
    }
    void run(int i){
        id=i;
        string stem="T"+to_string(id);
        bin.open(stem+".bin",ios::binary);
        stats.open(stem+".txt");
        iota(seq,seq+8,0);
        auto &G=weight[id];
        int score[8]={};
        for(int j=0;j<8;j++)for(int k=0;k<8;k++){
            cap[j][k]=2-G[j][k];score[j]+=G[j][k]*G[j][k];
        }
        for(int k=0;k<8;k++){
            stable_sort(seq+k,seq+8,[&](int a,int b){return score[a]>score[b];});
            for(int j=0;j<8;j++)score[j]+=32*G[j][seq[k]]*G[j][seq[k]];
        }
        dfs(0,1023,2047,0,0,0,0,0,Mask().set());
        if(start<n||!n)finish();
        bin.close();stats.close();assert(bin&&stats);
    }
};
int main(){
    static_assert(endian::native==endian::little);
    static_assert(sizeof(Row)==16);
    for(int a=0;a<2048;a++)if(pc(a)==4){
        int j=choices.size();choices.push_back(a);
        for(int b=0;b<2048;b++){
            if((a&b)==b)includeAll[b].set(j);
            for(int t=pc(a&b);t<=2;t++)filters[b][t].set(j);
            if(b<1024&&!(b&(a>>1)&~a))tieset[b].set(j);
        }
    }
    for(int a=0;a<=3;a++)for(int b=0;3*a+2*b<=10;b++){
        int id=a*256+b*16+10-3*a-2*b;
        recipes[id].init(id);
        cout<<id<<" "<<recipes[id].k<<endl;
    }
    ifstream in("pref.txt");
    int f,i,t,g,m[16],perm[8];
    while(in>>f>>i>>t>>g){
        Prefix p{f,i,t,f==0&&(i==40||i==41||i==154||i==155),{}};
        for(int &a:m)in>>a;
        for(int j=0;j<8;j++)for(int k=0;k<8;k++)if(j!=k){
            int h=pc(m[j+8]&m[k+8]);
            if(!P[t].empty())assert(weight[t][j][k]==h);
            weight[t][j][k]=h;
        }
        for(int a=0;a<g;a++){
            bool ident=true;
            for(int j=0;j<8;j++){in>>perm[j];ident&=perm[j]==j;}
            if(!ident){
                array<unsigned char,256> fun{};
                for(int v=1;v<256;v++)fun[v]=fun[v&(v-1)]|(1<<perm[low(v)]);
                p.actions.push_back(fun);
            }
        }
        assert(in);
        P[t].push_back(p);
    }
    #pragma omp parallel for schedule(dynamic,1)
    for(int j=0;j<86;j++){
        assert(!P[j].empty());Builder b;b.run(j);
        #pragma omp critical
        cout<<"type "<<j<<" "<<b.n<<endl;
    }
}
