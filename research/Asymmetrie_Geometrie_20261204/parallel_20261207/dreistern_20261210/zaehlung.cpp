#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Word=uint64_t;
using List=vector<Word>;
using Clock=chrono::steady_clock;
int countbits(Word x){return __builtin_popcountll(x);}
int first(Word x){return __builtin_ctzll(x);}
double seconds(Clock::time_point t){return chrono::duration<double>(Clock::now()-t).count();}
Word mix(Word x){
    x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);
}
struct Index {
    array<List,51> contains;
    int n,words;
    explicit Index(const List& masks):n(masks.size()),words((n+63)/64){
        for(auto& col:contains)col.resize(words);
        for(int i=0;i<n;++i)for(Word m=masks[i];m;m&=m-1)contains[first(m)][i/64]|=Word(1)<<(i%64);
    }
    void query(Word m,List& result,bool disjoint)const{
        int pos[8],c=0;
        for(;m;m&=m-1)pos[c++]=first(m);
        assert(c==8);
        for(int j=0;j<words;++j){
            Word seen=0,multiple=0;
            for(int p:pos){Word v=contains[p][j];multiple|=seen&v;seen|=v;}
            result[j]=disjoint?~seen:seen&~multiple;
        }
        if(n%64)result.back()&=(Word(1)<<(n%64))-1;
    }
};
array<List,3> read_data(const string& dir){
    ifstream f(dir+"/daten.bin",ios::binary);array<List,3> sets;
    for(auto& s:sets){
        uint32_t n=0;f.read((char*)&n,4);if(n>200000||!n)throw runtime_error("catalog size");
        s.resize(n);f.read((char*)s.data(),8*n);
    }
    if(!f)throw runtime_error("input");
    return sets;
}
void exact(const string& dir,const array<List,3>& sets,vector<int> selected,const string& prefix){
    const auto& [A,B,C]=sets;
    Index index(C);int words=index.words;
    vector<List> allowed(selected.size(),List(words));
    for(size_t i=0;i<selected.size();++i)index.query(A.at(selected[i]),allowed[i],false);
    List options(words);
    vector<map<int,int>> histogram(selected.size());
    ofstream output(dir+"/"+prefix+"_paare.bin",ios::binary);
    for(int j=0;j<int(B.size());++j){
        index.query(B[j],options,false);
        for(int k=0;k<int(selected.size());++k){
            if(A[selected[k]]&B[j])continue;
            int ways=0;
            for(int t=0;t<words;++t)ways+=countbits(options[t]&allowed[k][t]);
            ++histogram[k][ways];
            uint32_t record[3]={uint32_t(selected[k]),uint32_t(j),uint32_t(ways)};
            output.write((char*)record,sizeof(record));
        }
    }
    if(!output)throw runtime_error("pair records");
    ofstream hist(dir+"/"+prefix+"_hist.tsv");
    hist<<"S6\tS9_Fortsetzungen\tAnzahl_S7\n";
    for(size_t k=0;k<selected.size();++k)for(auto [v,n]:histogram[k])hist<<selected[k]<<"\t"<<v<<"\t"<<n<<"\n";
}
// Count common third stars in a deterministic subcatalog for every disjoint pair.
void global(const string& dir,const array<List,3>& sets){
    auto start=Clock::now();const auto& [A,B,C]=sets;
    vector<int> anchors(C.size());iota(anchors.begin(),anchors.end(),0);
    sort(anchors.begin(),anchors.end(),[](int a,int b){return mix(a)<mix(b);});
    anchors.resize(256);
    ofstream af(dir+"/anker.txt");for(int k:anchors)af<<k<<"\n";af.close();
    using Signature=array<Word,4>;
    vector<Signature> signature(B.size());
    auto make=[&](Word m){
        Signature sig{};
        for(int t=0;t<256;++t)if(countbits(m&C[anchors[t]])==1)sig[t/64]|=Word(1)<<(t%64);
        return sig;
    };
    for(size_t j=0;j<B.size();++j)signature[j]=make(B[j]);
    Index bi(B),ci(C);List compatible(bi.words),ones(ci.words);
    array<Word,257> histogram{};Word pairs69=0;
    int minimum=257,ai=-1,bj=-1;
    for(int i=0;i<int(A.size());++i){
        auto sig=make(A[i]);bi.query(A[i],compatible,true);
        ci.query(A[i],ones,false);
        for(auto x:ones)pairs69+=countbits(x);
        for(int k=0;k<bi.words;++k){
            for(Word v=compatible[k];v;v&=v-1){
                int j=k*64+first(v);const auto& t=signature[j];
                int n=countbits(sig[0]&t[0])+countbits(sig[1]&t[1])+countbits(sig[2]&t[2])+countbits(sig[3]&t[3]);
                ++histogram[n];
                if(n<minimum){minimum=n;ai=i;bj=j;}
            }
        }
    }
    ofstream h(dir+"/global.tsv");h<<"Ankerfortsetzungen\tAnzahl_Paare\n";
    for(int i=0;i<=256;++i)if(histogram[i])h<<i<<"\t"<<histogram[i]<<"\n";
    cout<<"Paare67 "<<accumulate(histogram.begin(),histogram.end(),Word(0))<<" Paare69 "<<pairs69
        <<" Minimum "<<minimum<<" Beispiel "<<ai<<" "<<bj<<" Sekunden "<<seconds(start)<<endl;
}
int main(int argc,char**argv){
    if(argc<3)return 2;
    string dir=argv[1],mode=argv[2];auto sets=read_data(dir);auto start=Clock::now();
    if(mode=="global")global(dir,sets);
    else{
        vector<int> selected;
        if(mode=="pilot"){ifstream f(dir+"/auswahl.txt");int i;while(f>>i)selected.push_back(i);}
        else if(mode=="block"&&argc==5){for(int i=stoi(argv[3]);i<stoi(argv[4]);++i)selected.push_back(i);}
        else return 2;
        if(selected.empty())return 3;
        exact(dir,sets,selected,mode=="pilot"?"pilot":"block_"+to_string(selected.front())+"_"+to_string(selected.back()+1));
        cout<<"Indices "<<selected.size()<<" Sekunden "<<seconds(start)<<endl;
    }
    return 0;
}
