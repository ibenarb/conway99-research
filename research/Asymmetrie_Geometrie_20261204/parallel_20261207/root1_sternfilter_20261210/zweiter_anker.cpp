#include <cstdint>
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using P=pair<int,int>;
using B=unsigned __int128;
B bit(int i){return B(1)<<i;}
int low(B x){auto a=(uint64_t)x;return a?__builtin_ctzll(a):64+__builtin_ctzll((uint64_t)(x>>64));}
int M[99][99],lookup[99][99];bitset<99>N[99];
B base[71],cont[28];
bool extend(int u,B *domains,int *owner,B&seen){
    B opts=domains[u]&~seen;
    while(opts){
        int j=low(opts);seen|=bit(j);
        if(owner[j]<0 || extend(owner[j],domains,owner,seen)){owner[j]=u;return true;}
        opts&=~seen;
    }
    return false;
}
bool hall(B *domains){
    int owner[71];fill(owner,owner+71,-1);
    vector<int> free;
    for(int i=0;i<71;i++){
        if(domains[i]&bit(i))owner[i]=i;
        else free.push_back(i);
    }
    for(int i:free){B seen=0;if(!extend(i,domains,owner,seen))return false;}
    return true;
}
bool caps(const vector<P>&added){
    for(auto [a,b]:added){
        if(N[a].count()>14 || N[b].count()>14 || (N[a]&N[b]).count()>1)return false;
        for(int j=0;j<99;j++){
            if(j!=a && N[b][j] && (N[j]&N[a]).count()>2-N[a][j])return false;
            if(j!=b && N[a][j] && (N[j]&N[b]).count()>2-N[b][j])return false;
        }
    }
    return true;
}
int main(int argc,char**argv){
    if(argc!=4)return 1;
    ifstream mf(argv[1]),df(argv[2]),rf(argv[3]);
    for(auto& row:M)for(auto& x:row)mf>>x;
    for(int i=0;i<71;i++)for(int j=0;j<71;j++){int x;df>>x;if(x)base[i]|=bit(j);}
    for(int j=0;j<71;j++){int a,b;df>>a>>b;cont[a]|=bit(j);cont[b]|=bit(j);}
    if(!mf||!df)return 2;
    vector<int> reps;int idx;while(rf>>idx)reps.push_back(idx);
    vector<P> axes,label;
    for(int i=2;i<16;i++)for(int j=i+1;j<16;j++)if(M[i][j]==1)axes.emplace_back(i,j);
    for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if(i/2!=j/2)label.emplace_back(i,j);
    for(int i=0;i<99;i++)for(int j=0;j<99;j++)N[i][j]=M[i][j]==1;
    for(int i=1;i<99;i++)if(i<2||i>=16){
        vector<int> n;for(int a=2;a<16;a++)if(M[i][a]==1)n.push_back(a);
        assert(n.size()==2);lookup[n[0]][n[1]]=lookup[n[1]][n[0]]=i;
    }
    array<int,7> order={0,1,2,3,4,5,6};int perm=0;
    for(int id:reps){
        while(perm<id/128){next_permutation(order.begin(),order.end());perm++;}
        int f[14],v[84];for(int i=0;i<7;i++){
            auto [a,b]=axes[order[i]];if(id>>i&1)swap(a,b);f[2*i]=a;f[2*i+1]=b;
        }
        for(int i=0;i<84;i++)v[i]=lookup[f[label[i].first]][f[label[i].second]];
        vector<P> pos={{14,0},{14,25},{2,0},{2,12},{43,42},{14,13},{14,34}};
        vector<P> neg={{2,14},{2,13},{2,34}};
        vector<int> marks={19,21,23,37,41,43,53,55};
        for(int a:marks)for(int b:marks)if(a<b)neg.emplace_back(a,b);
        vector<int>T;
        for(int j=0;j<84;j++){
            auto [a,b]=label[j];
            if(a==2||b==2){if(j!=0&&j!=12)neg.emplace_back(2,j);if(j!=0&&j!=25)neg.emplace_back(14,j);}
            if(a==3||b==3){
                T.push_back(j);if(j!=13&&j!=34)neg.emplace_back(14,j);
                if(j!=42&&j!=43){neg.emplace_back(43,j);neg.emplace_back(42,j);}
            }
        }
        auto restrict=[&](B* domain,int i,int j,bool value){
            int a=v[i],b=v[j];if(a>b)swap(a,b);
            if(a>=16 && a<28 && b>=28)domain[b-28]&=value?cont[a]:~cont[a];
        };
        B initial[71];copy(base,base+71,initial);
        vector<P> old;
        for(auto [i,j]:pos){
            restrict(initial,i,j,true);int a=v[i],b=v[j];
            if(!N[a][b]){N[a].set(b);N[b].set(a);old.emplace_back(a,b);}
        }
        for(auto [i,j]:neg)restrict(initial,i,j,false);
        uint64_t capmask=0,hallmask=0;int k=0;
        for(int a=35;a<=43;a++)for(int b=a+1;b<=43;b++){
            if(a==42&&b==43)continue;
            uint64_t flag=uint64_t(1)<<k++;
            bool ok=true;B domain[71];copy(initial,initial+71,domain);
            vector<P> extra;
            for(int j:T){
                bool value=(j==a||j==b);int u=v[2],w=v[j];
                if((value && M[u][w]==0)||(!value && N[u][w])){ok=false;break;}
                restrict(domain,2,j,value);
                if(value&&!N[u][w]){N[u].set(w);N[w].set(u);extra.emplace_back(u,w);}
            }
            if(ok&&caps(extra)){capmask|=flag;if(hall(domain))hallmask|=flag;}
            for(auto [u,w]:extra){N[u].reset(w);N[w].reset(u);}
        }
        assert(k==35);
        for(auto [u,w]:old){N[u].reset(w);N[w].reset(u);}
        cout<<id<<' '<<capmask<<' '<<hallmask<<'\n';
    }
}