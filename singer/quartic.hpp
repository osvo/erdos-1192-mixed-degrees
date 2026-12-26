#pragma once
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdint>
#include <cassert>
#include <numeric>
#include <string>
#include <map>
#include <fstream>
using namespace std;
using U=uint64_t;

struct Field{
    int Q,P;
    vector<int> ex,log;
    int mul(int x,int y) const {
        int z=0;
        while(y){
            if(y&1) z^=x;
            x<<=1;
            if(x>=Q)x^=P;
            y>>=1;
        }
        return z;
    }
    int pw(int x,int k) const{
        int z=1;
        while(k){
            if(k&1)z=mul(z,x);
            x=mul(x,x);k>>=1;
        }
        return z;
    }
    Field(int q):Q(q*q*q*q),ex(Q-1),log(Q,-1){
        vector<int> pr;
        int a=Q-1;
        for(int i=2;i*i<=a;++i)if(a%i==0){pr.push_back(i);while(a%i==0)a/=i;}
        if(a>1)pr.push_back(a);
        for(P=Q+1;P<2*Q;P+=2){
            if(pw(2,Q-1)!=1)continue;
            bool ok=true;
            for(int t:pr)if(pw(2,(Q-1)/t)==1)ok=false;
            if(ok)break;
        }
        assert(P<2*Q);
        int v=1;
        for(int k=0;k<Q-1;++k){
            ex[k]=v;
            assert(log[v]==-1);
            log[v]=k;
            v<<=1;if(v>=Q)v^=P;
        }
        assert(v==1);
    }
    vector<vector<int>> lines(int q){
        int n=(Q-1)/(q-1);
        vector<vector<int>> ls;
        vector<bool> marked(n); marked[0]=true;
        for(int i=1;i<n;++i)if(!marked[i]){
            vector<int>a{0,i};
            for(int k=0;k<q-1;++k) a.push_back(log[ex[i]^ex[k*n]]%n);
            sort(a.begin(),a.end());
            int cnt=0;
            for(int x:a)for(int y:a){
                int u=x-y;if(u<0)u+=n;
                if(!marked[u])++cnt;
                marked[u]=true;
            }
            if(cnt==q)continue;
            assert(cnt==q*(q+1));
            ls.push_back(a);
        }
        assert(int(ls.size())==q);
        return ls;
    }
};
