// Independent scalar enumeration. No index intersections and no common headers.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <array>
using namespace std;
using Mask=uint64_t;
bool singleton(Mask x){return x && !(x&(x-1));}
int main(int argc,char**argv){
    if(argc!=2)return 2;
    string d=argv[1];ifstream data(d+"/daten.bin",ios::binary);
    array<vector<Mask>,3> catalog;
    for(auto& c:catalog){uint32_t n=0;data.read((char*)&n,4);c.resize(n);data.read((char*)c.data(),8*n);}
    if(!data)return 3;
    auto& [a,b,c]=catalog;
    ifstream records(d+"/pilot_paare.bin",ios::binary);
    vector<int> reference(b.size(),-1);
    uint32_t r[3];
    while(records.read((char*)r,sizeof(r)))if(r[0]==0){if(reference.at(r[1])!=-1)return 4;reference[r[1]]=r[2];}
    vector<Mask> third;
    for(Mask z:c)if(singleton(a[0]&z))third.push_back(z);
    uint64_t trip=0;int pairs=0;
    for(size_t j=0;j<b.size();++j){
        if(a[0]&b[j]){if(reference[j]>=0)return 5;continue;}
        int n=0;
        for(Mask z:third)n+=singleton(b[j]&z);
        if(reference[j]!=n)throw runtime_error("direct count disagreement");
        trip+=n;++pairs;
    }
    cout<<"Vollstaendiger Direktblock S6=0: "<<pairs<<" Paare, "<<trip<<" Tripel.\n";
}
