#define main baum_einstieg
#include "baum.cpp"
#undef main
long long pass[7]{},rejected[7][6]{};
int b0,b1,commonEdge=-1,starSize;
void pilot(int depth,Mask used){
    Mask free=ALL&~used;
    int pos=0,other[2]{};
    if(depth==5){
        for(int b=0;b<K;++b)if(margin[focus][b])pos|=1<<b;
        for(int i=0;i<2;++i){
            auto [p,q]=lefts[depth+1+i];
            int a=p==focus?q:p;
            for(int b=0;b<K;++b)if(margin[a][b])other[i]|=1<<b;
        }
    }
    while(free){
        int j=low(free);free&=free-1;
        if(!possible(depth,j))continue;
        change(depth,j,-1);Mask next=used|bit(j);
        int slots=starSize-depth-1;
        bool extra=commonEdge>=0 && !(next&bit(commonEdge));
        if(margin[focus][b0]+margin[focus][b1]>slots+int(extra)){
            int old=classify(depth+1,next);
            assert(old!=5);
            ++rejected[depth+1][old];
        } else if(depth==5){
            auto [b,d]=rights[j];int avail=pos;
            if(!margin[focus][b])avail^=1<<b;
            if(!margin[focus][d])avail^=1<<d;
            Mask first=both[avail&other[0]]&~next,second=both[avail&other[1]]&~next;
            if(!first || !second || pc(first|second)<2)++rejected[6][1];
            else ++pass[6];
        } else ++pass[depth+1];
        // Baseline has no non-margin exclusions before level 6.
        if(depth<5)pilot(depth+1,next);
        change(depth,j,1);
    }
}
int main(int argc,char**argv){
    if(argc!=2)return 2;
    ifstream in(argv[1]);in>>focus;
    for(auto& p:lefts)in>>p[0]>>p[1];
    for(auto& p:rights)in>>p[0]>>p[1];
    for(auto& row:margin)for(int& x:row)in>>x;
    for(int& x:leftColor)in>>x;
    for(int& x:rightColor)in>>x;
    if(!in)return 3;
    vector<int> outside;
    for(int b=0;b<K;++b)if(!((rightColor[0]|rightColor[1])&(1<<b)))outside.push_back(b);
    assert(outside.size()==2);b0=outside[0];b1=outside[1];
    for(auto p:lefts)if(p[0]==focus||p[1]==focus)++starSize;
    for(int i=0;i<starSize;++i)assert(lefts[i][0]==focus || lefts[i][1]==focus);
    for(int j=0;j<N;++j){
        auto [b,d]=rights[j];at[b]|=bit(j);at[d]|=bit(j);
        if(b==b0&&d==b1)commonEdge=j;
        for(int s=0;s<(1<<K);++s)if((s&(1<<b))&&(s&(1<<d)))both[s]|=bit(j);
    }
    auto begin=Clock::now();
    pilot(0,0);
    for(int k=1;k<=6;k++){
        cout<<k<<" "<<pass[k];
        for(auto c:rejected[k])cout<<" "<<c;
        cout<<"\n";
    }
    cout<<"seconds "<<chrono::duration<double>(Clock::now()-begin).count()<<endl;
    return 0;
}
