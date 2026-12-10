#define main census_entry
#include "zaehlung.cpp"
#undef main
int main(int argc,char**argv){
    if(argc!=4)return 2;
    string dir=argv[1];int from=stoi(argv[2]),to=stoi(argv[3]);
    auto [A,B,C]=read_data(dir);auto start=Clock::now();
    if(from<0||to>int(A.size())||from>=to)return 3;
    Index index(C);int words=index.words;
    vector<List> aa(to-from,List(words));
    for(int i=from;i<to;++i)index.query(A[i],aa[i-from],false);
    List b(words);vector<Word> hist(C.size()+1),sums(to-from);
    vector<int> pairs(to-from),mn(to-from,C.size()),mx(to-from);
    for(int j=0;j<int(B.size());++j){
        index.query(B[j],b,false);
        for(int i=from;i<to;++i)if(!(A[i]&B[j])){
            int n=0;const Word* a=aa[i-from].data();
            for(int k=0;k<words;++k)n+=countbits(a[k]&b[k]);
            ++hist[n];sums[i-from]+=n;++pairs[i-from];
            mn[i-from]=min(mn[i-from],n);mx[i-from]=max(mx[i-from],n);
        }
    }
    string base=dir+"/bereich_"+to_string(from)+"_"+to_string(to);
    ofstream h(base+"_hist.tsv"),rows(base+"_zeilen.tsv");
    h<<"Fortsetzungen\tAnzahl_Paare\n";
    for(size_t n=0;n<hist.size();++n)if(hist[n])h<<n<<"\t"<<hist[n]<<"\n";
    rows<<"S6\tPaare\tTripel\tMinimum\tMaximum\n";
    for(int i=from;i<to;++i){int k=i-from;rows<<i<<"\t"<<pairs[k]<<"\t"<<sums[k]<<"\t"<<mn[k]<<"\t"<<mx[k]<<"\n";}
    cout<<"Block "<<from<<" "<<to<<" Sekunden "<<seconds(start)<<endl;
    return 0;
}
