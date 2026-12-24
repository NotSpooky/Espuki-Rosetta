#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define C(e) ({double t_=(e); if(!(fabs(t_)<INFINITY)) abort(); t_;})
int main(int c,char**v){long n=atol(v[1]),t=0;for(long y=0;y<n;y++){double b=y*2.4/n-1.2;for(long x=0;x<n;x++){double a=x*3.0/n-2.2,r=a,i=b;long k=0;for(;;){double rr=C(r*r),ii=C(i*i);if(k==1000||C(rr+ii)>4)break;double q=C(C(rr-ii)+a);i=C(C(C(2*r)*i)+b);r=q;k++;}t+=k;}}printf("%ld\n",t);}
