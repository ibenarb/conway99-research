#define main baum_einstieg
#include "baum.cpp"
#undef main
#include <map>
#include <set>
#include <unordered_map>
#include <string>
using Count=unsigned long long;
struct Projection {
    vector<int> rows,chosen;
    int a, demand[K]{}, edge[K][K]{}, forbidden[N]{};
    vector<Mask> sets;
    Count graphCount=0,assignments=0,usable=0;
    map<vector<int>,Count> cache;
    Projection(int star):a(star){
        for(int i=0;i<N;++i){
            auto [p,q]=lefts[i];if(p==a||q==a)rows.push_back(i);
        }
        for(auto& row:edge)fill(row,row+K,-1);
        for(int j=0;j<N;++j){
            auto [b,d]=rights[j];edge[b][d]=edge[d][b]=j;
            for(int i=0;i<int(rows.size());++i)if(!possible(rows[i],j))forbidden[j]|=1<<i;
        }
    }
    long long choose(int n,int k){
        if(k<0||k>n)return 0;
        long long val=1;
        for(int i=1;i<=k;i++)val=val*(n-i+1)/i;
        return val;
    }
    Count permanent(){
        int k=rows.size();
        // Forbidden board for ROOT1 has maximum degree 2. Its components
        // are paths and cycles. Rook numbers count disjoint forbidden cells.
        int adj[24]{};
        for(int j=0;j<k;++j){
            int f=forbidden[chosen[j]];
            adj[k+j]=f;
            for(int i=0;i<k;++i)if(f&(1<<i))adj[i]|=1<<(k+j);
        }
        int seen=0;vector<int> signature;
        for(int i=0;i<2*k;++i){
            assert(__builtin_popcount((unsigned)adj[i])<=2);
            if(!adj[i] || (seen&(1<<i)))continue;
            int wave=1<<i,deg=0,vertices=0;
            while(wave){
                int j=__builtin_ctz(wave);wave&=wave-1;
                if(seen&(1<<j))continue;
                seen|=1<<j;++vertices;deg+=__builtin_popcount((unsigned)adj[j]);
                wave|=adj[j]&~seen;
            }
            int edges=deg/2;
            signature.push_back(edges==vertices?-edges:edges);
        }
        sort(signature.begin(),signature.end());
        auto hit=cache.find(signature);
        if(hit!=cache.end())return hit->second;
        vector<long long> poly(k+1);poly[0]=1;
        for(int component:signature){
            int m=abs(component);
            vector<long long> next(k+1);
            for(int j=0;j<=k;++j){
                long long coeff=component>0?choose(m-j+1,j):
                    choose(m-j,j)+(j?choose(m-j-1,j-1):0);
                for(int u=0;u+j<=k;++u)next[u+j]+=poly[u]*coeff;
            }
            poly=next;
        }
        long long value=0,fac=1;
        for(int i=k;i>=0;--i){
            value+=(i%2?-1:1)*fac*poly[i];fac*=k-i+1;
        }
        assert(value>=0);
        {
            vector<long long> dp(1<<k);dp[0]=1;
            for(int mask=0;mask<(1<<k)-1;++mask){
                int j=__builtin_popcount((unsigned)mask);
                int free=((1<<k)-1)&~(mask|forbidden[chosen[j]]);
                while(free){int b=free&-free;free-=b;dp[mask|b]+=dp[mask];}
            }
            assert(value==dp.back());
        }
        return cache[signature]=value;
    }
    void graphs(int live){
        int p=-1,opts=0,best=10000;
        for(int v=0;v<K;++v)if((live&(1<<v))&&demand[v]){
            int allowed=0;
            for(int w=0;w<K;++w)if((live&(1<<w))&&demand[w]&&edge[v][w]>=0)allowed|=1<<w;
            int n=__builtin_popcount((unsigned)allowed);
            int options=demand[v]==1?n:n*(n-1)/2;
            if(!options)return;
            if(options<best){best=options;p=v;opts=allowed;}
        }
        if(p<0){
            assert(chosen.size()==rows.size());
            ++graphCount;auto c=permanent();assignments+=c;usable+=(c>0);
            if(c){Mask m=0;for(int j:chosen)m|=bit(j);sets.push_back(m);}
            return;
        }
        while(opts){
            int u=__builtin_ctz(opts);opts&=opts-1;--demand[u];chosen.push_back(edge[p][u]);
            if(demand[p]==1)graphs(live^(1<<p));
            else{
                int rest=opts;
                while(rest){
                    int w=__builtin_ctz(rest);rest&=rest-1;--demand[w];chosen.push_back(edge[p][w]);
                    graphs(live^(1<<p));chosen.pop_back();++demand[w];
                }
            }
            chosen.pop_back();++demand[u];
        }
    }
    void run(){
        set<array<int,K>> vectors;
        for(int u=-1;u<K;u++)for(int v=-1;v<K;v++){
            bool active0=leftColor[0]&(1<<a),active1=leftColor[1]&(1<<a);
            if((u>=0)!=active0 || (v>=0)!=active1)continue;
            if((u>=0 && !(rightColor[0]&(1<<u)))||(v>=0 && !(rightColor[1]&(1<<v))))continue;
            array<int,K> d;copy(margin[a],margin[a]+K,d.begin());
            if(u>=0)--d[u];
            if(v>=0)--d[v];
            if(*min_element(d.begin(),d.end())>=0)vectors.insert(d);
        }
        for(auto& d:vectors){copy(d.begin(),d.end(),demand);graphs((1<<K)-1);}
        cout<<a<<" "<<rows.size()<<" "<<vectors.size()<<" "<<graphCount<<" "<<usable<<" "<<assignments<<" "<<cache.size()<<endl;
    }
};
int main(int argc,char**argv){
    if(argc<2 || argc>3)return 2;
    ifstream in(argv[1]);in>>focus;
    for(auto& p:lefts)in>>p[0]>>p[1];
    for(auto& p:rights)in>>p[0]>>p[1];
    for(auto& row:margin)for(int& x:row)in>>x;
    for(int& x:leftColor)in>>x;
    for(int& x:rightColor)in>>x;
    if(!in)return 3;
    auto begin=Clock::now();
    vector<vector<Mask>> catalogs;
    for(int a=0;a<K;a++){
        Projection proj(a);proj.run();
        catalogs.push_back(move(proj.sets));
    }
    if(argc==3){
        ofstream out(argv[2],ios::binary);
        auto varint=[&](Mask v){
            while(v>=128){out.put(char((v&127)|128));v>>=7;}
            out.put(char(v));
        };
        for(auto sets:catalogs){
            sort(sets.begin(),sets.end());
            varint(sets.size());Mask previous=0;
            for(Mask m:sets){assert(m>previous);varint(m-previous);previous=m;}
        }
        out.close();if(!out)return 4;
    }
    unordered_map<Mask,int> cover;
    for(Mask m:catalogs[focus]){
        for(Mask t=m;;t=(t-1)&m){
            ++cover[t];if(!t)break;
        }
    }
    bool done[2]{};
    for(int a=0;a<K;++a){
        if(a==focus||catalogs[a].size()>160000)continue;
        bool linked=any_of(lefts,lefts+N,[&](Pair p){return (p[0]==focus&&p[1]==a)||(p[1]==focus&&p[0]==a);});
        if(done[linked])continue;
        done[linked]=true;
        long long total=0;
        for(size_t i=0;i<catalogs[a].size();++i){
            Mask m=catalogs[a][i];long long ways=0;
            for(Mask t=m;;t=(t-1)&m){
                int k=pc(t);
                if(k>=int(linked)){
                    auto hit=cover.find(t);
                    if(hit!=cover.end())ways+=((k-int(linked))%2?-1LL:1LL)*(linked?k:1)*hit->second;
                }
                if(!t)break;
            }
            if(i%997==0){
                long long direct=0;
                for(Mask q:catalogs[focus])direct+=pc(m&q)==int(linked);
                assert(direct==ways);
            }
            total+=ways;
        }
        cout<<"pair "<<focus<<" "<<a<<" "<<linked<<" "<<catalogs[focus].size()*catalogs[a].size()<<" "<<total<<endl;
    }
    cout<<"seconds "<<chrono::duration<double>(Clock::now()-begin).count()<<endl;
    return 0;
}
