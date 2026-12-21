// Independent check, one H edge. Linux, g++ -O3 -std=c++20 -fopenmp
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
using I=__int128;
using T=long long;
constexpr U bit(int i){return U(1)<<i;}
int pc(U x){return __builtin_popcountll(x);}
#define EACH(i,v) for(U left##i=(v),i;left##i&&(i=__builtin_ctzll(left##i),1);left##i&=left##i-1)
struct Interval{
    T l,h;
};
struct Trial {
    int id,f,a,b,B[8],S[8],X[11]={},d[11]={},paircap[8][8]={};
    U A[43]={};
    T cnt[12]={};
    vector<string> unknown,low;
    void flip(int i,int j){A[i]^=bit(j);A[j]^=bit(i);}
    int q(int i,int j){
        if(i==j)return 14-pc(A[i]);
        return 2-int(A[i]>>j&1)-pc(A[i]&A[j]);
    }
    bool check(int n,int begin=0){
        for(int i=begin;i<n;i++)for(int j=0;j<=i;j++)if(q(i,j)<0)return false;
        return true;
    }
    int mat(int i,int j){return 1+27*(i==j)-9*int(A[i]>>j&1);}
    // 1 = positive definite, -1 = indefinite, 0 = deliberately undecided.
    int test(){
        constexpr T scale=1LL<<40, limit=1LL<<50;
        Interval M[35][35];
        for(int i=0;i<35;i++)for(int j=0;j<=i;j++){
            T v=mat(i,j)*scale;
            M[i][j]={v,v};
        }
        for(int k=0;k<35;k++){
            auto p=M[k][k];
            if(p.h<0)return -1;
            if(p.l<=0)return 0;
            for(int i=k+1;i<35;i++)for(int j=k+1;j<=i;j++){
                auto u=M[i][k],v=M[j][k];
                I aa=I(u.l)*v.l,ab=I(u.l)*v.h,ba=I(u.h)*v.l,bb=I(u.h)*v.h;
                I lo=min({aa,ab,ba,bb}),hi=max({aa,ab,ba,bb});
                I l=I(M[i][j].l)-hi/(hi>0?p.l:p.h)-1;
                I h=I(M[i][j].h)-lo/(lo<0?p.l:p.h)+1;
                if(l< -limit||h>limit)return 0;
                M[i][j]={T(l),T(h)};
            }
        }
        return 1;
    }
    int rank7(){
        int m[43][43],r=0,inv[]={0,1,4,5,2,3,6};
        for(int i=0;i<43;i++)for(int j=0;j<43;j++)m[i][j]=(mat(i,j)+14)%7;
        for(int j=0;j<43;j++){
            int i=r;
            while(i<43&&!m[i][j])i++;
            if(i==43)continue;
            swap(m[r],m[i]);
            for(i=r+1;i<43;i++)if(m[i][j]){
                int t=m[i][j]*inv[m[r][j]]%7;
                for(int l=j;l<43;l++)m[i][l]=(m[i][l]+42-t*m[r][l])%7;
            }
            if(++r>36)return r;
        }
        return r;
    }
    string dump(int n){
        string s=to_string(id);
        for(int i=0;i<n;i++)s+=" "+to_string(A[i]);
        return s;
    }
    struct Star{
        U w[4]={},link[4]={};
        int cross=0;
    };
    void inside(Star &s,int mask,vector<Star>&out){
        if(!mask){out.push_back(s);return;}
        int i=__builtin_ctz(mask);
        mask^=1<<i;
        EACH(j,mask)if(pc(s.w[i]&s.w[j])==1){
            s.link[i]=bit(j);s.link[j]=bit(i);
            inside(s,mask^bit(j),out);
            s.link[i]=s.link[j]=0;
        }
    }
    int cap[35][35];
    bool take(U w,int change){
        if(change<0)EACH(i,w)EACH(j,w&(bit(i+1)-1))if(cap[i][j]<=0)return false;
        EACH(i,w)EACH(j,w&(bit(i+1)-1))cap[i][j]+=change;
        return true;
    }
    void lists(int c,int other,vector<Star>&out){
        int P[4],n=0;
        U N=0,Z=0;
        for(int i=0;i<8;i++)for(int k=0;k<q(c,i);k++){assert(n<4);P[n++]=i;}
        assert(n==4);
        for(int i=8;i<16;i++)if(q(c,i))N|=bit(i);
        for(int i=24;i<35;i++)if(q(c,i))Z|=bit(i);
        vector<U> W[4];
        for(int t=0;t<4;t++){
            if(t&&P[t]==P[t-1]){W[t]=W[t-1];continue;}
            EACH(i,N)EACH(j,Z)EACH(k,Z&(bit(j)-1)){
                U w=bit(c)|bit(P[t])|bit(i)|bit(j)|bit(k);
                if(pc(A[c]&w)>1||pc(A[other]&w)>2)continue;
                if(!take(w,-1))continue;
                take(w,1);
                U seen=0,twice=0;
                bool ok=true;
                EACH(h,w){
                    if(A[h]&twice){ok=false;break;}
                    twice|=seen&A[h];seen|=A[h];
                }
                if(ok&&!(twice&w))W[t].push_back(w);
            }
            if(W[t].empty())return;
        }
        Star s;
        auto dfs=[&](auto &self,int t)->void{
            if(t==4){
                int free=0;s.cross=0;
                for(int i=0;i<4;i++){
                    if(!(A[c]&s.w[i]))free|=1<<i;
                    if(pc(A[other]&s.w[i])==1)s.cross|=1<<i;
                }
                inside(s,free,out);return;
            }
            for(U w:W[t]){
                if(t&&P[t]==P[t-1]&&w<=s.w[t-1])continue;
                bool ok=true;
                for(int i=0;i<t;i++)if(pc(w&s.w[i])>2)ok=false;
                if(!ok||!take(w,-1))continue;
                s.w[t]=w;self(self,t+1);
                take(w,1);
            }
        };
        dfs(dfs,0);
    }
    int uncertain=0;
    void match(int m,int n){
        if(!m){
            if(!check(43,35))return;
            cnt[6]++;
            if(uncertain)cnt[9]++;
            int r=rank7();
            if(r<=36){
                cnt[7]++;low.push_back(to_string(r)+" "+dump(43));
            }
            return;
        }
        int i=__builtin_ctz(m);
        EACH(j,n){
            flip(i+35,j+39);
            match(m^bit(i),n^bit(j));
            flip(i+35,j+39);
        }
    }
    void put(const Star &s,int base){
        for(int j=0;j<4;j++){
            A[base+j]^=s.w[j]|(s.link[j]<<base);
            EACH(i,s.w[j])A[i]^=bit(base+j);
        }
    }
    void extend(){
        cnt[3]++;
        int answer=test();
        if(answer<0)return;
        uncertain=!answer;
        if(!answer){cnt[8]++;unknown.push_back(dump(35));}
        cnt[4]++;
        for(int i=0;i<35;i++)for(int j=0;j<=i;j++)cap[i][j]=q(i,j);
        vector<Star> l,r;
        lists(a+16,b+16,l);
        if(l.empty())return;
        lists(b+16,a+16,r);
        if(r.empty())return;
        cnt[5]++;
        T before=cnt[6];
        for(auto &x:l){
            put(x,35);
            for(auto &y:r)if(pc(x.cross)==pc(y.cross)){
                put(y,39);
                if(check(35))match(x.cross,y.cross);
                put(y,39);
            }
            put(x,35);
        }
        if(!answer)unknown.back()+=" "+to_string(cnt[6]-before);
    }
    void zgraph(int i){
        while(i<11&&!d[i])i++;
        if(i==11){extend();return;}
        int options=0;
        for(int j=i+1;j<11;j++)if(d[j]&&q(24+i,24+j))options|=1<<j;
        for(int s=options;s;s=(s-1)&options)if(pc(s)==d[i]){
            EACH(j,s){flip(i+24,j+24);d[j]--;}
            bool ok=true;
            EACH(j,s|bit(i)){
                for(int k=16;k<35;k++)if(q(j+24,k)<0){ok=false;break;}
                if(!ok)break;
            }
            if(ok)zgraph(i+1);
            EACH(j,s){flip(i+24,j+24);d[j]++;}
        }
    }
    void complete(){
        cnt[1]++;
        int w=0;
        for(int j=0;j<11;j++){d[j]=pc(X[j])-2;w+=d[j]*(d[j]-1)/2;}
        if(w>4)return;
        for(int j=0;j<11;j++)EACH(i,X[j])flip(16+i,24+j);
        if(check(35)){cnt[2]++;zgraph(0);}
        for(int j=0;j<11;j++)EACH(i,X[j])flip(16+i,24+j);
    }
    bool column(int j,int x){
        if(pc(x)<2||pc(x)>5)return false;
        for(int i=0;i<j;i++)if(pc(X[i]&x)>2)return false;
        EACH(i,x)EACH(k,x&(bit(i)-1))if(!paircap[i][k])return false;
        X[j]=x;
        EACH(i,x)EACH(k,x&(bit(i)-1))--paircap[i][k];
        return true;
    }
    void undo(int j){
        EACH(i,X[j])EACH(k,X[j]&(bit(i)-1))++paircap[i][k];
    }
    // Distribute the six residual rows among four slots using their exact quotas.
    vector<array<int,4>> side(int c){
        array<int,4> v;v.fill(1<<c);
        vector<array<int,4>> out;
        auto add=[&](auto &self,int i)->void{
            if(i==8){
                if(is_sorted(v.begin(),v.end())&&all_of(v.begin(),v.end(),[](int h){return pc(h)>=2&&pc(h)<=5;}))out.push_back(v);
                return;
            }
            if(i==a||i==b){self(self,i+1);return;}
            for(int m=0;m<16;m++)if(pc(m)==2-pc(S[i]&S[c])){
                EACH(j,m)v[j]^=1<<i;
                self(self,i+1);
                EACH(j,m)v[j]^=1<<i;
            }
        };
        add(add,0);return out;
    }
    bool four(int j,const array<int,4>&v){
        for(int h=0;h<4;h++)if(!column(j+h,v[h])){
            while(h)undo(j+ --h);
            return false;
        }
        return true;
    }
    void run(){
        cnt[0]++;
        int both=0,one=0;
        for(int i=0;i<8;i++){
            EACH(j,B[i])flip(8+i,j);
            EACH(j,S[i])flip(16+i,j);
            for(int j=0;j<i;j++)paircap[i][j]=2-pc(S[i]&S[j])-((i==b&&j==a)||(i==a&&j==b));
            if(i!=a&&i!=b)(pc(S[i]&(S[a]|S[b]))==2?both:one)|=1<<i;
        }
        flip(16+a,16+b);
        assert(column(0,(1<<a)|(1<<b)));
        auto L=side(a),R=side(b);
        for(int u=one;;u=(u-1)&one){
            int x=u|both,y=(one^u)|both;
            if(x<=y&&column(1,x)){
                if(column(2,y)){
                    for(auto &l:L)if(four(3,l)){
                        for(auto &r:R)if(four(7,r)){
                            complete();
                            for(int j=7;j<11;j++)undo(j);
                        }
                        for(int j=3;j<7;j++)undo(j);
                    }
                    undo(2);
                }
                undo(1);
            }
            if(!u)break;
        }
    }
};
int main(){
    vector<Trial> work;
    ifstream in("mark.txt");
    Trial v;
    while(in>>v.f>>v.a>>v.b){
        for(int &x:v.B)in>>x;
        for(int &x:v.S)in>>x;
        assert(in);v.id=work.size();work.push_back(v);
    }
    assert(work.size()==1310);
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<int(work.size());i++)work[i].run();
    ofstream out("kante.tsv"),un("offen35.txt"),low("rang43.txt");
    T sums[10]={};
    for(auto &r:work){
        out<<r.id<<"\t"<<r.f;
        for(int j=0;j<10;j++){out<<"\t"<<r.cnt[j];sums[j]+=r.cnt[j];}
        out<<"\n";
        for(auto &s:r.unknown)un<<s<<"\n";
        for(auto &s:r.low)low<<s<<"\n";
    }
    for(T v:sums)cout<<v<<" ";
    cout<<endl;
    out.close();un.close();low.close();assert(out&&un&&low);
}
