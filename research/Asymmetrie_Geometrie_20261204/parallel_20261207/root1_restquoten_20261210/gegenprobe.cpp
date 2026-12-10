#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Mask = uint64_t;
using Signature = array<int,12>;
int main(int argc, char** argv){
    if(argc!=3)return 1;
    ifstream in(argv[1]);ifstream catalog(argv[2],ios::binary);
    int f[3],quota[12][12],ends[51][2];
    for(int& x:f)in>>x;
    for(auto& row:quota)for(int& x:row)in>>x;
    for(auto& pair:ends)for(int& x:pair)in>>x;
    map<Signature,vector<Mask>> groups[2];
    for(int s=0;s<2;s++){
        uint32_t length=0;catalog.read(reinterpret_cast<char*>(&length),4);
        for(unsigned j=0;j<length;j++){
            Mask m=0;catalog.read(reinterpret_cast<char*>(&m),8);
            Signature sig;
            copy(quota[f[s]],quota[f[s]]+12,sig.begin());
            for(int h=0;h<51;h++)if(m&(Mask(1)<<h))
                for(int v:ends[h])sig[v]--;
            groups[s][sig].push_back(m);
        }
    }
    if(!in || !catalog)return 2;
    uint64_t closed=0;
    for(const auto& [a,X]:groups[0])for(const auto& [b,Y]:groups[1]){
        bool fails=false;
        for(int j=0;j<12;j++)if(a[j]+b[j]>(j>=2?2:0))fails=true;
        if(fails)for(Mask x:X)for(Mask y:Y)closed+=((x&y)==0);
    }
    cout<<closed<<" independently counted pairs\n";
    return closed==151589689?0:3;
}