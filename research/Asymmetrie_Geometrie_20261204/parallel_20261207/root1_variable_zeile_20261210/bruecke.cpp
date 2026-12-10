#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <fstream>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using P=pair<int,int>;
int M[99][99],lookup[99][99],cnt[99][99],deg[99];
bitset<99> adj[99];
int main(int argc,char**argv){
    if(argc!=2)return 1;
    ifstream in(argv[1]);
    for(auto& row:M)for(auto& x:row)in>>x;
    if(!in)return 2;
    vector<int>N;
    for(int i=0;i<99;i++)if(M[0][i]==1)N.push_back(i);
    vector<P> axes,label;
    for(int i:N)for(int j:N)if(i<j&&M[i][j]==1)axes.emplace_back(i,j);
    assert(axes.size()==7);
    for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if(i/2!=j/2)label.emplace_back(i,j);
    for(int v=1;v<99;v++)if(M[0][v]!=1){
        vector<int> p;for(int a:N)if(M[a][v]==1)p.push_back(a);
        assert(p.size()==2);lookup[p[0]][p[1]]=lookup[p[1]][p[0]]=v;
    }
    for(int i=0;i<99;i++)for(int j=0;j<99;j++)adj[i][j]=M[i][j]==1;
    for(int i=0;i<99;i++){
        deg[i]=adj[i].count();
        for(int j=0;j<99;j++)cnt[i][j]=(adj[i]&adj[j]).count();
    }
    vector<P> positive={{14,0},{14,25},{2,0},{2,12}},negative;
    vector<int> marks={19,21,23,37,41,43,53,55};
    for(int i:marks)for(int j:marks)if(i<j)negative.emplace_back(i,j);
    for(int i=0;i<84;i++)if(label[i].first==2||label[i].second==2){
        if(i!=0 && i!=25)negative.emplace_back(14,i);
        if(i!=0 && i!=12)negative.emplace_back(2,i);
    }
    array<int,7> perm={0,1,2,3,4,5,6};
    ofstream mask(string(argv[1])+".bits",ios::binary); unsigned char bucket=0;
    int total=0,passed=0;
    do{for(int flip=0;flip<128;flip++){
        if(total && !(total%8)){mask.put(bucket);bucket=0;} total++;
        int f[14];for(int i=0;i<7;i++){
            auto [a,b]=axes[perm[i]];if(flip>>i&1)swap(a,b);
            f[2*i]=a;f[2*i+1]=b;
        }
        auto vertex=[&](int i){return lookup[f[label[i].first]][f[label[i].second]];};
        bool valid=true;
        for(auto [i,j]:negative)if(M[vertex(i)][vertex(j)]==1){valid=false;break;}
        if(!valid)continue;
        vector<P> add;
        for(auto [i,j]:positive){
            int a=vertex(i),b=vertex(j);
            if(M[a][b]==0){valid=false;break;}
            if(M[a][b]!=1)add.emplace_back(a,b);
        }
        if(!valid)continue;
        for(auto [a,b]:add){adj[a].set(b);adj[b].set(a);}
        for(auto [a,b]:add){
            if(adj[a].count()>14 || adj[b].count()>14 || (adj[a]&adj[b]).count()>1){valid=false;break;}
            for(int j=0;j<99 && valid;j++){
                if(j!=a && adj[b][j] && (adj[a]&adj[j]).count()>2-adj[a][j])valid=false;
                if(j!=b && adj[a][j] && (adj[b]&adj[j]).count()>2-adj[b][j])valid=false;
            }
        }
        for(auto [a,b]:add){adj[a].reset(b);adj[b].reset(a);}
        if(valid){
            if(!passed){cout<<"mapping";for(auto a:f)cout<<" "<<a;cout<<"\n";}
            bucket|=1u<<((total-1)%8); passed++;
        }
    }}while(next_permutation(perm.begin(),perm.end()));
    mask.put(bucket);
    cout<<total<<" tested "<<passed<<" survived\n";
}