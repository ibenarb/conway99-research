#define main census_entry
#include "zaehlung.cpp"
#undef main
int main(int argc,char**argv){
    if(argc!=2)return 2;
    string dir=argv[1];auto [A,B,C]=read_data(dir);ifstream f(dir+"/vier.bin",ios::binary);
    int j=0;while(A[0]&B[j])++j;
    List third;
    for(Word c:C)if(countbits(c&A[0])==1 && countbits(c&B[j])==1)third.push_back(c);
    for(int t=0;t<2;++t){
        uint32_t label,pattern,n;f.read((char*)&label,4);f.read((char*)&pattern,4);f.read((char*)&n,4);
        List all(n),fourth;f.read((char*)all.data(),8*n);if(!f)return 3;
        for(Word v:all)if(countbits(v&A[0])==int(pattern&1) && countbits(v&B[j])==int((pattern>>1)&1))fourth.push_back(v);
        Word total=0;int least=n,most=0,zero=0;
        for(Word c:third){
            Word usedTwice=c&(A[0]|B[j]);int ways=0;
            for(Word v:fourth)ways+=!(v&usedTwice) && countbits(v&c)==int((pattern>>2)&1);
            least=min(least,ways);most=max(most,ways);total+=ways;zero+=(ways==0);
        }
        cout<<"S6 0 S7 "<<j<<" S9 "<<third.size()<<" Viertlabel "<<label<<" Fortsetzungen "<<total
            <<" Minimum "<<least<<" Maximum "<<most<<" ohne "<<zero<<endl;
    }
    return 0;
}
