#define main census_entry
#include "zaehlung.cpp"
#undef main
int main(int argc,char**argv){
    if(argc!=2)return 2;
    auto [A,B,C]=read_data(argv[1]);Index ci(C);
    // Upper-bound min(deg_C(A),deg_C(B)) using bins of deg_C(B).
    List options(ci.words);vector<int> degreeB(B.size());
    const int width=1024;
    map<int,List> bins;
    for(size_t j=0;j<B.size();++j){
        ci.query(B[j],options,false);for(Word v:options)degreeB[j]+=countbits(v);
        bins[degreeB[j]/width].push_back(B[j]);
    }
    vector<int> ends;
    vector<Index> bybin;
    for(auto& [key,items]:bins){ends.push_back((key+1)*width-1);bybin.emplace_back(items);}
    uint64_t upper=0,pairs=0;int maximum=0;
    List temp;
    for(Word a:A){
        ci.query(a,options,false);int deg=0;for(Word v:options)deg+=countbits(v);
        for(size_t b=0;b<bybin.size();++b){
            const auto& index=bybin[b];temp.resize(index.words);index.query(a,temp,true);
            int mult=0;for(Word v:temp)mult+=countbits(v);
            int bound=min(deg,ends[b]);
            upper+=uint64_t(mult)*bound;pairs+=mult;
            if(mult)maximum=max(maximum,bound);
        }
    }
    assert(pairs==3373532734ULL);
    cout<<"Paare "<<pairs<<" Obergrenze_Tripel "<<upper<<" Obergrenze_je_Paar "<<maximum<<endl;
    return 0;
}
