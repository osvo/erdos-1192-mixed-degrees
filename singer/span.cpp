/* Affine spans of the trace parameters at every h, including h=1.
   Elements in GF(q^2) are represented by bit strings of length 2e. */
#include <algorithm>
#include <array>
#include <cassert>
#include <functional>
#include <iostream>
#include <vector>
using namespace std;
struct Basis{
    int first=0,rank=-1;
    array<int,10> row{};
    void insert(int s){
        if(rank<0){first=s;rank=0;return;}
        int x=s^first;
        for(int j=0;j<rank;j++)x=min(x,x^row[j]);
        if(!x)return;
        assert(rank<int(row.size()));
        row[rank++]=x;
        sort(row.begin(),row.begin()+rank,greater<int>());
    }
};
void spans(int e){
    int q=1<<e;
    // Work in the quadratic extension, without constructing the quartic field.
    int Q=q*q;
    vector<int> exp(Q-1);
    int poly;
    for(poly=Q+1;poly<2*Q;poly+=2){
        int v=1,j=0;
        do{
            exp[j++]=v;
            v*=2;if(v>=Q)v^=poly;
        }while(j<Q-1&&v!=1);
        if(j==Q-1&&v==1)break;
    }
    assert(poly<2*Q);
    vector<int> t;
    for(int j=0;j<Q-1;j++)if((exp[j]^exp[j*q%(Q-1)])==1)t.push_back(j);
    assert(int(t.size())==q);
    vector<Basis> B(Q);
    for(int i=0;i<q;i++)for(int j=i;j<q;j++){
        int a=t[i]+t[j], s=exp[t[i]]^exp[t[j]];
        for(int k=j;k<q;k++){
            int h=exp[(a+t[k])%(Q-1)];
            if(B[h].rank<e)B[h].insert(s^exp[t[k]]);
        }
    }
    assert(B[1].rank==((e&1)?1:-1));
    int absent=0,small=0,full=0,low=e;
    for(int h=2;h<Q;h++){
        int r=B[h].rank;
        if(r<0)absent++;
        else if(r<e)small++;
        else full++;
        low=min(low,r);
    }
    assert(absent+small+full==Q-2);
    cout<<q<<','<<poly<<','<<B[1].rank<<','<<absent<<','<<small<<','<<full<<','<<low<<'\n';
}
int main(){
    cout<<"q,polynomial,rank_h1,other_absent,other_short,other_full,other_min_rank\n";
    for(int e=2;e<=10;e++)spans(e);
}
