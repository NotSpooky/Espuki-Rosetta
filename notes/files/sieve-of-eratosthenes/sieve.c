#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){long n=atol(v[1]);char*f=calloc(n+1,1);for(long i=2;i*i<=n;i++)if(!f[i])for(long j=i*i;j<=n;j+=i)f[j]=1;long k=0;for(long i=2;i<=n;i++)k+=!f[i];printf("%ld\n",k);}
