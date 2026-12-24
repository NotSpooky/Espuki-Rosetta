#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){long n=atol(v[1]),t=0;for(long y=0;y<n;y++){double b=y*2.4/n-1.2;for(long x=0;x<n;x++){double a=x*3.0/n-2.2,r=a,i=b;long k=0;while(k<1000&&r*r+i*i<=4){double q=r*r-i*i+a;i=2*r*i+b;r=q;k++;}t+=k;}}printf("%ld\n",t);}
