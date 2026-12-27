#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define RW 2560
#define RH 800
static unsigned char R[RH][RW];
#define NX 640
#define NY 200
#define NT 120
#define N (NX*NY*NT*2)
static float *G;static int*P;static float*SX,*SY,*ST;
typedef struct{float f;int i;}H;static H*h;static int hn;static size_t hc=30000000;
static void push(float f,int i){if((size_t)hn+2>=hc)return;int k=++hn;while(k>1&&h[k/2].f>f){h[k]=h[k/2];k/=2;}h[k].f=f;h[k].i=i;}
static H pop(){H r=h[1],l=h[hn--];int k=1;while(2*k<=hn){int c=2*k;if(c<hn&&h[c+1].f<h[c].f)c++;if(h[c].f>=l.f)break;h[k]=h[c];k=c;}h[k]=l;return r;}
static double SWC=10;double L,W,WB,RO,Rmin,M;
static int in(double x,double y){int i=(x+22)*20,j=(y+14)*20;return i>=0&&j>=0&&i<RW&&j<RH&&R[j][i];}
static int ok(double x,double y,double t){double c=cos(t),s=sin(t),a0=-RO-M,a1=L-RO+M,w=W/2+M;
 for(double a=a0;a<=a1+.001;a+=(a1-a0)/40){if(!in(x+a*c-w*s,y+a*s+w*c)||!in(x+a*c+w*s,y+a*s-w*c))return 0;}
 for(double b=-w;b<=w+.001;b+=w/6){if(!in(x+a0*c-b*s,y+a0*s+b*c)||!in(x+a1*c-b*s,y+a1*s+b*c))return 0;}return 1;}
static int id(double x,double y,double t,int d){int i=(x+22)*5,j=(y+14)*5;double q=t/(2*M_PI);q-=floor(q);int k=((int)(q*NT+.5))%NT;return(((j*NX+i)*NT)+k)*2+d;}
int main(int c,char**v){/* raster L W WB RO Rmin M sx sy st gx gy gt out*/
 FILE*f=fopen(v[1],"rb");if(fread(R,1,RW*RH,f)!=RW*RH)return 2;fclose(f);double*q[]={&L,&W,&WB,&RO,&Rmin,&M};for(int i=0;i<6;i++)*q[i]=atof(v[2+i]);
 double sx=atof(v[8]),sy=atof(v[9]),st=atof(v[10])*M_PI/180,gx=atof(v[11]),gy=atof(v[12]),gt=atof(v[13])*M_PI/180;
 if(!ok(sx,sy,st)){puts("START BLOCKED");return 1;}if(!ok(gx,gy,gt)){puts("GOAL BLOCKED");return 1;}
 G=malloc(N*4L);P=malloc(N*4L);SX=malloc(N*4L);SY=malloc(N*4L);ST=malloc(N*4L);h=malloc(sizeof(H)*hc);for(long i=0;i<N;i++)G[i]=1e9;
 int s0=id(sx,sy,st,0);G[s0]=0;P[s0]=-1;SX[s0]=sx;SY[s0]=sy;ST[s0]=st;push(0,s0);int g=-1;static unsigned char D[N];
 while(hn){int i=pop().i;if(D[i])continue;D[i]=1;double x=SX[i],y=SY[i],t=ST[i];
  double e=fabs(remainder(t-gt,2*M_PI));int ex=gt<-1.5&&gy<0;if(ex?(y<gy+.3&&y>gy-4&&e<.2):(fabs(gt)>3?(fabs(x-gx)<.8&&e<.2):(fabs(x-gx)<.22&&fabs(y-gy)<.3&&e<.06))){g=i;break;}
  for(int d=0;d<2;d++)for(int k=-2;k<=2;k++){double K=k/2./Rmin,l=(d?-1:1)*.35,X=x,Y=y,T=t;int good=1;
   for(int m=0;m<2&&good;m++){double dt=K*l/2;X+=l/2*cos(T+dt/2);Y+=l/2*sin(T+dt/2);T+=dt;good=ok(X,Y,T);}
   if(!good)continue;int j=id(X,Y,T,d);if(j<0||j>=N||D[j])continue;float n=G[i]+.35*(d?1.3:1)+((i&1)!=d?SWC:0)+.02*abs(k);
   if(n<G[j]-1e-4){G[j]=n;P[j]=i;SX[j]=X;SY[j]=Y;ST[j]=T;push(n+hypot(X-gx,Y-gy),j);}}}
 if(g<0){double b=-99,by=0,bt=0,lo=99,lx=0;for(long i=0;i<N;i++)if(D[i]){if(SX[i]>b){b=SX[i];by=SY[i];bt=ST[i];}if(SY[i]<lo){lo=SY[i];lx=SX[i];}}printf("NO ROUTE; furthest s %.1f d %.1f angle %.0f; lowest d %.1f at s %.1f\n",b,by,bt*57.3,lo,lx);return 1;}int sw=0,n=0;for(int i=g;P[i]>=0;i=P[i]){n++;if((i&1)!=(P[i]&1))sw++;}
 printf("OK direction changes %d, path %.0f m\n",sw,n*.35);
 if(c>14){f=fopen(v[14],"w");for(int i=g;i>=0;i=P[i])fprintf(f,"%.3f %.3f %.4f %d\n",SX[i],SY[i],ST[i],i&1);fclose(f);}return 0;}
