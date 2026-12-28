// Pusu sahnesinin suyu: MLS-MPM (parçacık + ızgara). Katılar sütun haritasıyla verilir: her karede (x,y) için alt, üst, hız.
// ./fizik girdi.bin cikti.bin   girdi: int nx,ny,nz,F,C; float dx,z0; yatak[nx*ny]; kare başına C katı x {alt,ust,vx,vy,vz}[nx*ny]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef float f;
int nx,ny,nz,F,C;f dx,z0;f*yat,*kat;
#define I(i,j,k) (((size_t)(i)*ny+(j))*nz+(k))
int main(int c,char**v){
  FILE*g=fopen(v[1],"rb"),*o=fopen(v[2],"wb");int h[5];f q[2];if(!g||!o||fread(h,4,5,g)!=5||fread(q,4,2,g)!=2)return 1;
  nx=h[0];ny=h[1];nz=h[2];F=h[3];C=h[4];dx=q[0];z0=q[1];size_t S=(size_t)nx*ny,KS=S*5*C;yat=malloc(S*4);kat=malloc(KS*F*4);if(fread(yat,4,S,g)!=S||fread(kat,4,KS*F,g)!=KS*F)return 2;
  size_t G=S*nz;f*gm=malloc(G*4),*gv=malloc(G*12);const f c0=13,K=c0*c0,dt0=.28f*dx/(c0+5);int alt=(int)ceilf(1.f/24/dt0);f dt=1.f/24/alt,id=1/dx;
  size_t cap=S*nz*2,n=0;f*x=malloc(cap*12),*u=calloc(cap,12),*B=calloc(cap,36);
  for(int i=3;i<nx-3;i++)for(int j=3;j<ny-3;j++)for(int k=0;k<nz-3;k++)for(int a=0;a<8;a++){
    f X=i+.25f+.5f*(a&1),Y=j+.25f+.5f*((a>>1)&1),Z=k+.25f+.5f*(a>>2);size_t s=(size_t)i*ny+j;f z=z0+Z*dx;if(z>0||z<yat[s])continue;int ic=0;for(int m=0;m<C;m++){f*t=kat+S*5*m;if(z>t[s]&&z<t[S+s])ic=1;}
    if(ic||n>=cap)continue;x[3*n]=X;x[3*n+1]=Y;x[3*n+2]=Z;n++;}
  fprintf(stderr,"parcacik %zu izgara %dx%dx%d alt adim %d\n",n,nx,ny,nz,alt);f*d=malloc(n*4);int T=omp_get_max_threads();
  // iplik başına x dilimi: parçacıklar x'e göre sıralanır, komşu dilimler sırayla yazılır (kilitsiz)
  int*bas=malloc((nx+1)*sizeof(int)*2);unsigned*sr=malloc(n*4),*kim=malloc(n*4);for(size_t p=0;p<n;p++)kim[p]=p;f*x2=malloc(n*12),*u2=malloc(n*12),*B2=malloc(n*36);unsigned*k2=malloc(n*4);
  #define AG f*P=x+3*p;int b0=(int)(P[0]-.5f),b1=(int)(P[1]-.5f),b2=(int)(P[2]-.5f);f w[3][3];{f r[3]={P[0]-b0,P[1]-b1,P[2]-b2};for(int e=0;e<3;e++){w[0][e]=.5f*(1.5f-r[e])*(1.5f-r[e]);w[1][e]=.75f-(r[e]-1)*(r[e]-1);w[2][e]=.5f*(r[e]-.5f)*(r[e]-.5f);}}
  int BL=4,nb=(nx+BL-1)/BL;int*bb=malloc((nb+1)*sizeof(int));
  for(int kr=0;kr<F;kr++){
    for(int st=0;st<alt;st++){
      if(st%12==0){ // sırala
        memset(bas,0,(nx+1)*sizeof(int));for(size_t p=0;p<n;p++)bas[(int)(x[3*p]-.5f)+1]++;for(int i=0;i<nx;i++)bas[i+1]+=bas[i];int*im=bas+nx+1;memcpy(im,bas,nx*sizeof(int));for(size_t p=0;p<n;p++)sr[im[(int)(x[3*p]-.5f)]++]=p;
        #pragma omp parallel for
        for(size_t p=0;p<n;p++){size_t s=sr[p];memcpy(x2+3*p,x+3*s,12);memcpy(u2+3*p,u+3*s,12);memcpy(B2+9*p,B+9*s,36);k2[p]=kim[s];}
        f*t=x;x=x2;x2=t;t=u;u=u2;u2=t;t=B;B=B2;B2=t;unsigned*y=kim;kim=k2;k2=y;}
      // her blok yalnız kendi başlangıç aralığında; 12 adımda en çok ~1 hücre kayar, blok 4 hücre, 3 renk
      for(int i=0;i<=nb;i++){int a=i*BL;bb[i]=a>=nx?(int)n:bas[a];}
      for(int gec=0;gec<2;gec++){
        #pragma omp parallel for
        for(size_t i=0;i<G;i++){gm[i]=0;if(gec)gv[3*i]=gv[3*i+1]=gv[3*i+2]=0;}
        for(int rn=0;rn<3;rn++){
          #pragma omp parallel for schedule(dynamic)
          for(int bl=rn;bl<nb;bl+=3)for(size_t p=bb[bl];p<(size_t)bb[bl+1];p++){AG
            f s=0;f*M=B+9*p,*U=u+3*p;if(gec){f r=d[p]/8;s=r>1?K*(r-1):0;s*=dt*4*id*id;} // baskı: yalnız sıkışınca
            for(int a=0;a<3;a++)for(int b=0;b<3;b++){f wab=w[a][0]*w[b][1];size_t Q=I(b0+a,b1+b,b2);for(int e=0;e<3;e++){f W=wab*w[e][2];gm[Q+e]+=W;if(gec){f D[3]={(b0+a-P[0])*dx,(b1+b-P[1])*dx,(b2+e-P[2])*dx};f*Z=gv+3*(Q+e);for(int l=0;l<3;l++)Z[l]+=W*(U[l]+M[3*l]*D[0]+M[3*l+1]*D[1]+M[3*l+2]*D[2]+s*D[l]);}}}}}
        if(!gec){
          #pragma omp parallel for
          for(size_t p=0;p<n;p++){AG f r=0;for(int a=0;a<3;a++)for(int b=0;b<3;b++){size_t Q=I(b0+a,b1+b,b2);for(int e=0;e<3;e++)r+=w[a][0]*w[b][1]*w[e][2]*gm[Q+e];}d[p]=r;}}
      }
      f tt=(f)st/alt;int k1=kr+1<F?kr+1:kr;
      #pragma omp parallel for
      for(int i=0;i<nx;i++)for(int j=0;j<ny;j++){size_t s=(size_t)i*ny+j;int kn=i<nx-1-i?i:nx-1-i;int kj=j<ny-1-j?j:ny-1-j;if(kj<kn)kn=kj;f so=kn<9?1-.05f*(9-kn)*dt*240:1;if(so<0)so=0;
        for(int k=0;k<nz;k++){size_t Q=I(i,j,k);if(gm[Q]<=0)continue;f*Z=gv+3*Q,m=1/gm[Q];for(int l=0;l<3;l++)Z[l]*=m;Z[2]-=9.81f*dt;for(int l=0;l<3;l++)Z[l]*=so;f z=z0+k*dx;
          for(int m_=0;m_<C;m_++){f*A=kat+KS*kr+S*5*m_,*E=kat+KS*k1+S*5*m_;f a=A[s]*(1-tt)+E[s]*tt,b=A[S+s]*(1-tt)+E[S+s]*tt;if(A[S+s]<A[s]||E[S+s]<E[s]){if(tt<.5f){a=A[s];b=A[S+s];}else{a=E[s];b=E[S+s];}}if(z>=a&&z<=b)for(int l=0;l<3;l++)Z[l]=A[(2+l)*S+s]*(1-tt)+E[(2+l)*S+s]*tt;}
          if(z<yat[s]){f*N_=Z;f gx=(yat[s+(i<nx-1?ny:0)]-yat[s-(i?ny:0)])/(2*dx),gy=(yat[s+(j<ny-1)]-yat[s-(j>0)])/(2*dx),L=1/sqrtf(1+gx*gx+gy*gy);f N3[3]={-gx*L,-gy*L,L},vn=N_[0]*N3[0]+N_[1]*N3[1]+N_[2]*N3[2];if(vn<0)for(int l=0;l<3;l++)Z[l]=(Z[l]-vn*N3[l])*.97f;}
          if((i<3&&Z[0]<0)||(i>nx-4&&Z[0]>0))Z[0]=0;if((j<3&&Z[1]<0)||(j>ny-4&&Z[1]>0))Z[1]=0;if((k<2&&Z[2]<0)||(k>nz-4&&Z[2]>0))Z[2]=0;}}
      #pragma omp parallel for
      for(size_t p=0;p<n;p++){AG f U[3]={0},M[9]={0};for(int a=0;a<3;a++)for(int b=0;b<3;b++){size_t Q=I(b0+a,b1+b,b2);for(int e=0;e<3;e++){f W=w[a][0]*w[b][1]*w[e][2],*Z=gv+3*(Q+e),D[3]={b0+a-P[0],b1+b-P[1],b2+e-P[2]};for(int l=0;l<3;l++){U[l]+=W*Z[l];for(int y=0;y<3;y++)M[3*l+y]+=4*id*W*Z[l]*D[y];}}}
        f hz=sqrtf(U[0]*U[0]+U[1]*U[1]+U[2]*U[2]);if(!(hz<14)){f z=hz>0?14/hz:0;if(!(z>=0))z=0;for(int l=0;l<3;l++)U[l]=U[l]*z;memset(M,0,36);}
        f N3[3]={nx,ny,nz};for(int l=0;l<3;l++){P[l]+=dt*id*U[l];if(!(P[l]>2.01f))P[l]=2.01f;if(P[l]>N3[l]-3.01f)P[l]=N3[l]-3.01f;}memcpy(u+3*p,U,12);memcpy(B+9*p,M,36);}
    }
    // kare çıktısı: sütun yüzeyi + yüzeyin üstündeki parçacıklar
    unsigned char*sy=calloc(G,1);for(size_t p=0;p<n;p++){size_t Q=I((int)x[3*p],(int)x[3*p+1],(int)x[3*p+2]);if(sy[Q]<255)sy[Q]++;}f*H=malloc(S*4);
    for(int i=0;i<nx;i++)for(int j=0;j<ny;j++){size_t s=(size_t)i*ny+j;f y=yat[s];int bos=0;for(int k=0;k<nz;k++){f z=z0+k*dx;if(z+dx<yat[s])continue;int kt=0;for(int m=0;m<C;m++){f*A=kat+KS*kr+S*5*m;if(z+dx*.5f>=A[s]&&z+dx*.5f<=A[S+s])kt=1;}int a=sy[I(i,j,k)];if(a>=3){y=z+dx*(a<8?a/8.f:1);bos=0;}else if(!kt&&++bos>=1)break;}H[s]=y;}
    fwrite(H,4,S,o);unsigned m=0;for(size_t p=0;p<n;p++){size_t s=(size_t)((int)x[3*p])*ny+(int)x[3*p+1];if(z0+x[3*p+2]*dx>H[s]+.35f*dx)sr[m++]=p;}fwrite(&m,4,1,o);
    for(unsigned a=0;a<m;a++){size_t p=sr[a];f r[6];for(int l=0;l<3;l++){r[l]=x[3*p+l];r[3+l]=u[3*p+l];}fwrite(r,4,6,o);fwrite(&kim[p],4,1,o);}fflush(o);free(sy);free(H);if(kr%6==0)fprintf(stderr,"kare %d sicrayan %u sure %.0f\n",kr,m,omp_get_wtime());}
  return 0;}
