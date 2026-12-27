// Independent tail diagnostic in long double: local interpolation and tanh-sinh.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using Real=long double;
constexpr int D=16;
constexpr Real p=1.5L;
struct Sample {
    Real measure;
    int start;
    std::array<Real,D> row{};
    Sample(Real x,Real w,int n,int end):measure(w) {
        x=fabsl(x)*n;
        start=std::min(int(x)-D/2+1,end-D+1);
        for(int i=0;i<D;++i) {
            row[i]=1;
            for(int j=0;j<D;++j) if(i!=j)
               row[i]*=(x-start-j)/(i-j);
        }
    }
    Real diff(const std::vector<Real>& V,Real base)const{
        Real s=0;
        for(int i=0;i<D;++i)s+=row[i]*(V[std::abs(start+i)]-base);
        return s;
    }
};
void solve(int n,int R,int m) {
    const int end=R*n;
    Real pi=acosl(-1);
    std::vector<Real> V(end+1),next(V),P(V);
    std::vector<std::vector<Sample>> table(end+1);
    for(int i=0;i<=end;++i){
        Real x=Real(i)/n;
        P[i]=powl(p,x);
        V[i]=1.5L*x*x+.02L*(P[i]-1);
        Real len=std::min(1.L,132.L/P[i]);
        for(int j=-4*m;j<=4*m;++j){
            Real u=Real(j)/m;
            Real a=pi*sinhl(u)/2;
            Real t=1/(1+expl(-2*a));
            Real w=pi*coshl(u)/(4*m*coshl(a)*coshl(a));
            if(w<1e-29L) continue;
            table[i].emplace_back(x-1+len*t,len*len*w*t,n,end);
            if(len==1)table[i].emplace_back(x+t,w*(1-t),n,end);
        }
    }
    Real err=0,b=0;
    for(int it=0;it<R+103;++it){
        err=0;
        for(int i=0;i<=end;++i){
            Real base=V[std::max(0,i-n)],z=0;
            for(const auto& v:table[i])z+=v.measure*expl(-p*v.diff(V,base));
            next[i]=p*base-logl(z);
        }
        b=next[0];
        for(int i=0;i<=end;++i){
            next[i]-=b;
            err=std::max(err,fabsl(V[i]-next[i])/P[i]);
        }
        V.swap(next);
    }
    Real worst=V[1];
    for(int i=1;i<5*n;++i)worst=std::min(worst,V[i+1]+V[i-1]-2*V[i]);
    std::cout<<"min second difference "<<worst<<" peak log "<<-b/(p-1)<<"\n";
    assert(worst>0);
    Real avg=0,re=0,im=0;
    for(int j=0;j<n;++j){
        int i=end-n+j;
        Real v=(V[i]-b/(p-1))/P[i];
        avg+=v/n;
        re+=v*cosl(2*pi*j/n)/n;
        im-=v*sinl(2*pi*j/n)/n;
    }
    std::cout<<std::setprecision(17)<<n<<" "<<R<<" "<<m<<" residual "<<err
             <<" mean "<<avg<<" first "<<re<<" "<<im<<"\n";
}
int main(){
    solve(16,106,16);
    solve(24,114,20);
}
