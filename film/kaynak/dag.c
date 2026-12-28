// çıktı: film/dag.npz (kaynak/dag.py çalıştırır)
// akarsu aşındırmasıyla sıradağ: örtük akarsu gücü (Braun-Willett) + yamaç yayılımı
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 1024
#define M (N*N)
static float h[M],u[M],a[M];static int r[M],st[M],nd[M],ds[M+1],sk[M];static float L[M];
static float rnd(){return rand()/(float)RAND_MAX;}
int main(){FILE*f=fopen("/tmp/dn/kal.f32","rb");if(fread(u,4,M,f)!=M)return 1;fclose(f);srand(3);
 for(int i=0;i<M;i++)h[i]=rnd()*.4f+u[i]*20.f;
 float dx=300.f/N,dt=1.f;int dj[8]={1,-1,0,0,1,1,-1,-1},di[8]={0,0,1,-1,1,-1,1,-1};
 for(int s=0;s<600;s++){
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){int k=i*N+j;r[k]=k;L[k]=1;if(i==0)continue;float b=0;
   for(int q=0;q<8;q++){int y=i+di[q],x=(j+dj[q]+N)%N;if(y<0||y>=N)continue;float l=dx*(q<4?1.f:1.4142f),e=(h[k]-h[y*N+x])/l;if(e>b){b=e;r[k]=y*N+x;L[k]=l;}}}
  for(int k=0;k<=M;k++)ds[k]=0;for(int k=0;k<M;k++)ds[r[k]+1]++;for(int k=0;k<M;k++)ds[k+1]+=ds[k];
  static int w[M];for(int k=0;k<M;k++)w[k]=ds[k];for(int k=0;k<M;k++)nd[w[r[k]]++]=k;
  int n=0;for(int k=0;k<M;k++)if(r[k]==k){int sp=0;sk[sp++]=k;while(sp){int c=sk[--sp];st[n++]=c;for(int q=ds[c];q<ds[c+1];q++)if(nd[q]!=c)sk[sp++]=nd[q];}}
  for(int k=0;k<M;k++)a[k]=dx*dx;for(int q=n-1;q>=0;q--)if(r[st[q]]!=st[q])a[r[st[q]]]+=a[st[q]];
  for(int k=0;k<M;k++)if(k>=N)h[k]+=u[k]*dt;
  for(int q=0;q<n;q++){int k=st[q];if(r[k]==k){if(k>=N){float b=1e9;int i=k/N,j=k%N;for(int q=0;q<8;q++){int y=i+di[q],x=(j+dj[q]+N)%N;if(y<0||y>=N)continue;float v=h[y*N+x];if(v<b)b=v;}h[k]=b+.001f+.004f*rnd();}continue;}float F=.075f*dt*powf(a[k],.45f)/L[k];h[k]=(h[k]+F*h[r[k]])/(1+F);
   float mx=h[r[k]]+L[k]*1.5f;if(h[k]>mx)h[k]=mx;} // kayma açısı
  static float g[M];for(int i=1;i<N-1;i++)for(int j=0;j<N;j++){int k=i*N+j;g[k]=h[i*N+(j+1)%N]+h[i*N+(j+N-1)%N]+h[k+N]+h[k-N]-4*h[k];}
  for(int i=1;i<N-1;i++)for(int j=0;j<N;j++)h[i*N+j]+=.02f*g[i*N+j];
 }
 f=fopen("/tmp/dn/dag.f32","wb");fwrite(h,4,M,f);fclose(f);float m=0;for(int k=0;k<M;k++)if(h[k]>m)m=h[k];printf("max %f\n",m);}
