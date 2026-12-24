#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N (1<<22)
static char*T[N];static unsigned h(const char*s,int n){unsigned x=2166136261u;while(n--)x=(x^(unsigned char)*s++)*16777619u;return x;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");char*l=0;size_t z=0;ssize_t n;
 while((n=getline(&l,&z,f))>0){if(l[n-1]=='\n')l[--n]=0;unsigned i=h(l,n)&(N-1);while(T[i])i=(i+1)&(N-1);T[i]=strdup(l);}
 int on=0;long k=0;
 while((n=getline(&l,&z,stdin))>0){char*p;
  if((p=strstr(l,"<title>"))&&p-l<8){p+=7;char*e=strstr(p,"</title>");on=0;if(e){*e=0;int m=e-p;unsigned i=h(p,m)&(N-1);while(T[i]&&strcmp(T[i],p))i=(i+1)&(N-1);if(T[i]){on=1;k=0;printf("\x01%s\n",p);}}continue;}
  if(on){if(strstr(l,"<redirect title=")){fputs(l,stdout);on=0;continue;} if(strstr(l,"</page>")){on=0;continue;} if(k<14000){fwrite(l,1,n>5000?5000:n,stdout);if(n>5000)putchar('\n');k+=n;}}
 }}
