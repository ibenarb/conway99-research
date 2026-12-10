// Independent focus-star census. Lexicographic elimination of vertices
// and direct subset DP for the bijections. No rook polynomial.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
constexpr int K=12;
array<array<int,2>,51> lefts,rights;
int focus,T[K][K],lc[2],rc[2],degree[K],id[K][K];
vector<int> slots,chosen;
long long sets=0,total=0;
void assign_vertices(int a){
    while(a<K && !degree[a])++a;
    if(a==K){
        int n=slots.size();vector<int> dp(1<<n);dp[0]=1;
        for(int mask=0;mask<(1<<n)-1;++mask){
            if(!dp[mask])continue;
            auto [b,c]=rights[chosen[__builtin_popcount((unsigned)mask)]];
            for(int i=0;i<n;++i)if(!(mask&(1<<i))){
                auto [p,q]=lefts[slots[i]];
                if(T[p][b]&&T[p][c]&&T[q][b]&&T[q][c])dp[mask|(1<<i)]+=dp[mask];
            }
        }
        total+=dp.back();sets+=bool(dp.back());return;
    }
    for(int u=a+1;u<K;u++)if(id[a][u]>=0&&degree[u]){
        --degree[u];chosen.push_back(id[a][u]);
        if(degree[a]==1)assign_vertices(a+1);
        else for(int v=u+1;v<K;v++)if(id[a][v]>=0&&degree[v]){
            --degree[v];chosen.push_back(id[a][v]);assign_vertices(a+1);
            chosen.pop_back();++degree[v];
        }
        chosen.pop_back();++degree[u];
    }
}
int main(int argc,char**argv){
    if(argc!=2)return 2;
    ifstream in(argv[1]);in>>focus;
    for(auto& p:lefts)in>>p[0]>>p[1];
    for(auto& p:rights)in>>p[0]>>p[1];
    for(auto& row:T)for(int& x:row)in>>x;
    for(int& x:lc)in>>x;for(int& x:rc)in>>x;
    if(!in)return 3;
    for(auto& r:id)fill(r,r+K,-1);
    for(int i=0;i<51;++i){
        auto [a,c]=lefts[i];if(a==focus||c==focus)slots.push_back(i);
        auto [b,d]=rights[i];id[b][d]=id[d][b]=i;
    }
    assert(slots.size()==8);
    set<array<int,K>> residues;
    for(int b=0;b<K;++b)for(int d=0;d<K;++d)if((rc[0]&(1<<b))&&(rc[1]&(1<<d))){
        array<int,K> need;copy(T[focus],T[focus]+K,need.begin());
        --need[b];--need[d];if(*min_element(need.begin(),need.end())>=0)residues.insert(need);
    }
    assert((lc[0]&(1<<focus))&&(lc[1]&(1<<focus)));
    for(auto need:residues){copy(need.begin(),need.end(),degree);assign_vertices(0);}
    cout<<focus<<" "<<sets<<" "<<total<<endl;
}
