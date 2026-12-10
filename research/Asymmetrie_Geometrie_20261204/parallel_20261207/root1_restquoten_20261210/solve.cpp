#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Mask = uint64_t;
struct Pair { int a,b; };
struct Row { int id,a,b; };
int focus[3], quota[12][12], rem[12][12], chosen[22], nodes, budget;
Pair target[51];
Row row[22];
Mask star[3], domains[22];
int special[12][12], need[12][12];
bool isfocus(int a){return a==focus[0] || a==focus[1] || a==focus[2];}
// Integral flow assigns degree two at every special label on both sides.
bool specials(){
    int cap[22][22]={};
    for(int i=2;i<12;i++){
        cap[0][i-1]=2;
        cap[i+9][21]=2;
        for(int j=2;j<12;j++) cap[i-1][j+9]=rem[i][j];
    }
    for(int f=0;f<20;f++){
        int queue[22]={},parent[22]; fill(parent,parent+22,-1);parent[0]=0;
        int n=1;
        for(int k=0;k<n && parent[21]<0;k++){
            int u=queue[k];
            for(int v=1;v<22;v++) if(cap[u][v]>0 && parent[v]<0){
                parent[v]=u;queue[n++]=v;
            }
        }
        if(parent[21]<0)return false;
        for(int v=21;v;v=parent[v]){cap[parent[v]][v]--;cap[v][parent[v]]++;}
    }
    for(int i=2;i<12;i++) for(int j=2;j<12;j++)special[i][j]=cap[j+9][i-1];
    return true;
}
bool visit(int depth, Mask used,bool coupled){
    if(++nodes>budget)return false;
    if(depth==22)return !coupled || specials();
    int best=-1, size=52; Mask choices=0;
    for(int i=0;i<22;i++) if(chosen[i]<0){
        Mask valid=0;
        for(Mask bits=domains[i]&~used;bits;bits&=bits-1){
            int h=__builtin_ctzll(bits);
            Pair p=target[h]; Row r=row[i];
            if(rem[r.a][p.a]>0 && rem[r.a][p.b]>0 && rem[r.b][p.a]>0 && rem[r.b][p.b]>0)
                valid|=Mask(1)<<h;
        }
        int count=__builtin_popcountll(valid);
        if(!count)return false;
        if(count<size){best=i;size=count;choices=valid;}
    }
    Row r=row[best];
    for(;choices && nodes<=budget;choices&=choices-1){
        int h=__builtin_ctzll(choices);Pair p=target[h];
        chosen[best]=h;
        for(int a:{r.a,r.b})for(int b:{p.a,p.b})rem[a][b]--;
        if(visit(depth+1,used|(Mask(1)<<h),coupled))return true;
        for(int a:{r.a,r.b})for(int b:{p.a,p.b})rem[a][b]++;
        chosen[best]=-1;
    }
    return false;
}
int main(int argc,char** argv){
    if(argc!=5)return 1;
    ifstream in(argv[1]);ofstream out(argv[2]);budget=stoi(argv[3]);int stage=stoi(argv[4]);
    for(int& x:focus)in>>x;
    for(auto& r:quota)for(int& x:r)in>>x;
    for(auto& p:target)in>>p.a>>p.b;
    int n;in>>n;if(n!=22)return 2;
    for(auto& r:row)in>>r.id>>r.a>>r.b;
    in>>star[0]>>star[1]>>n;
    for(int k=0;k<n;k++){
        int index;in>>index>>star[2];
        for(int i=0;i<22;i++){
            domains[i]=(Mask(1)<<51)-1;
            for(int j=0;j<3;j++)
                if(row[i].a==focus[j] || row[i].b==focus[j])domains[i]&=star[j];
                else domains[i]&=~star[j];
        }
        bool impossible=false;
        for(int b=0;b<12;b++){
            int demand=0;
            for(int j=0;j<3;j++){
                int a=focus[j],v=quota[a][b];
                for(int h=0;h<51;h++)if((star[j]>>h)&1)
                    v-=(target[h].a==b || target[h].b==b);
                need[a][b]=v;demand+=v;
                if(v<0) return 3;
            }
            if(demand>(b>=2?2:0))impossible=true;
        }
        for(int i=0;i<12;i++)copy(quota[i],quota[i]+12,rem[i]);
        fill(chosen,chosen+22,-1);nodes=0;
        bool ok=(!stage || !impossible) && visit(0,0,stage);
        out<<index<<' '<<(ok?"Y":stage && impossible?"Q":nodes>budget?"?":"N")<<' '<<nodes;
        if(ok){
            for(int x:chosen)out<<' '<<x;
            if(stage)for(int i=2;i<12;i++)for(int j=2;j<12;j++)for(int c=0;c<special[i][j];c++)out<<' '<<i*12+j;
        }
        out<<'\n';
    }
    return in.fail() || !out.good();
}