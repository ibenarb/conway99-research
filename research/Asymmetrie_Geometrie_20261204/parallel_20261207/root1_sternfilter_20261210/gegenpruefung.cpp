#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
int main(int argc,char**argv){
    if(argc!=3)return 1;
    ifstream input(argv[1]),records(argv[2]);
    int m[99][99];for(auto& r:m)for(int& x:r)input>>x;
    array<bitset<99>,99> orig;
    for(int u=0;u<99;u++)for(int w=0;w<99;w++)orig[u][w]=m[u][w]==1;
    vector<pair<int,int>>axes,labels;
    for(int u=2;u<16;u++)for(int w=u+1;w<16;w++)if(m[u][w]==1)axes.emplace_back(u,w);
    int index[16][16]={};
    for(int v=1;v<99;v++)if(v<2||v>=16){
        vector<int> ls;for(int u=2;u<16;u++)if(m[u][v]==1)ls.push_back(u);
        assert(ls.size()==2);index[ls[0]][ls[1]]=index[ls[1]][ls[0]]=v;
    }
    for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if(i/2!=j/2)labels.emplace_back(i,j);
    array<int,7> order={0,1,2,3,4,5,6};int ord=0,id,checked=0;uint64_t cap,hall;
    while(records>>id>>cap>>hall){
        while(ord<id/128){next_permutation(order.begin(),order.end());ord++;}
        int f[14],v[84];
        for(int i=0;i<7;i++){
            auto [u,w]=axes.at(order[i]);f[2*i]=id&(1<<i)?w:u;f[2*i+1]=u+w-f[2*i];
        }
        for(int i=0;i<84;i++)v[i]=index[f[labels[i].first]][f[labels[i].second]];
        auto base=orig;
        for(auto [i,j]:vector<pair<int,int>>{{14,0},{14,25},{2,0},{2,12},{43,42},{14,13},{14,34}}){
            base[v[i]].set(v[j]);base[v[j]].set(v[i]);
        }
        int k=0;
        for(int a=35;a<=43;a++)for(int b=a+1;b<=43;b++){
            if(a==42&&b==43)continue;
            int w=v[2];auto n=base;bool ok=true;
            for(int j=0;j<84;j++)if(labels[j].first==3||labels[j].second==3){
                int q=v[j];bool chosen=j==a||j==b;
                if(chosen){
                    if(m[w][q]==0)ok=false;
                    n[w].set(q);n[q].set(w);
                }else if(n[w][q])ok=false;
            }
            // Only these three neighbourhoods can differ from the checked parent.
            for(int u:{w,v[a],v[b]}){
                if(n[u].count()>14)ok=false;
                for(int s=0;ok && s<99;s++)if(s!=u && (n[u]&n[s]).count()+n[u][s]>2)ok=false;
            }
            assert(ok==bool(cap&(uint64_t(1)<<k)));k++;
        }
        assert(k==35 && cap==hall);checked++;
    }
    assert(checked==26968);
    cout<<35*checked<<" independently checked geometric decisions\n";
}