#define main census_entry
#include "zaehlung.cpp"
#undef main
struct Block{int lo,hi; Word common;List accept;};
vector<Block> group(const List& masks,const Index& index,int threshold){
    vector<Block> result;List current(index.words);Word common=0;
    List temp(index.words);int start=0;
    for(int i=0;i<int(masks.size());++i){
        index.query(masks[i],temp,false);int overlap=0;
        if(i>start)for(int k=0;k<index.words;++k)overlap+=countbits(current[k]&temp[k]);
        if(i>start && (overlap<threshold||i-start>=512)){
            result.push_back({start,i,common,current});start=i;
        }
        if(i==start){current=temp;common=masks[i];}
        else {for(int k=0;k<index.words;++k)current[k]&=temp[k];common&=masks[i];}
    }
    result.push_back({start,int(masks.size()),common,current});
    return result;
}
int main(int argc,char**argv){
    if(argc<4||argc>5)return 2;
    auto [A,B,C]=read_data(argv[1]);Index ci(C);
    auto start=Clock::now();
    int target=stoi(argv[2]),threshold=stoi(argv[3]);
    auto as=group(A,ci,threshold),bs=group(B,ci,threshold);
    cout<<"Gruppen "<<as.size()<<" "<<bs.size()<<endl;
    Word safe=0,skip=0,individual=0,rechecks=0;
    auto enough=[&](const List& a,const List& b){
        int n=0;
        for(int p=0;p<ci.words;p+=32){
            int d=0;
            for(int w=p;w<min(ci.words,p+32);++w)d+=countbits(a[w]&b[w]);
            n+=d;if(n>=target)return true;
        }
        return false;
    };
    cout<<"Aufbau_Sekunden "<<seconds(start)<<endl;
    bool benchmark=argc==5;
    int groupno=0;
    for(auto& a:as){
        int no=groupno++;
        if(benchmark && no%max(1,int(as.size()/32))!=0)continue;
        for(auto& b:bs){
            Word area=Word(a.hi-a.lo)*(b.hi-b.lo);
            if(a.common&b.common){skip+=area;continue;}
            if(enough(a.accept,b.accept)){safe+=area;continue;}
            ++rechecks;
            vector<List> bsets(b.hi-b.lo,List(ci.words));
            for(int j=b.lo;j<b.hi;++j)ci.query(B[j],bsets[j-b.lo],false);
            List x(ci.words);
            for(int i=a.lo;i<a.hi;++i){
                ci.query(A[i],x,false);
                for(int j=b.lo;j<b.hi;++j){
                    if(A[i]&B[j]){++skip;continue;}
                    ++individual;
                    if(!enough(x,bsets[j-b.lo]))throw runtime_error("threshold fails");
                    ++safe;
                }
            }
        }
    }
    if(!benchmark)assert(safe+skip==A.size()*B.size());
    cout<<(benchmark?"Teilmessung ":"Untergrenze ")<<target<<" Gruppenmindestgroesse "<<threshold<<" Gesamt "<<safe+skip
        <<" einzeln_nachgeprueft "<<individual<<" verfeinerte_Bloecke "<<rechecks<<" Sekunden "<<seconds(start)<<endl;
    return 0;
}
