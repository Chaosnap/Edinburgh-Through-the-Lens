/* The Flowers of Edinburgh, 24 fps digital intermediate.
 * Input is display-referred BlenDLSS RGB, Cycles Z and four Vector channels.
 * Film gates never share colour across cuts. No optical flow or in-betweening.
 * Build this one local C file as a shared library. Parallel strips in finish.py.
 */
#include <math.h>
#include <stdint.h>
#if defined(_WIN32)
#define API __declspec(dllexport)
#else
#define API __attribute__((visibility("default")))
#endif
typedef struct { float b,g,r,z; } px;
typedef struct { float x,y,p,q; } speed;
typedef struct { float x,y; } vec;
typedef unsigned char u8;
static inline float sq(float a){return a*a;}
static inline float low(float a,float b){return a<b?a:b;}
static inline float high(float a,float b){return a>b?a:b;}
static inline float gate(float a){return low(1,high(a,0));}
static inline float range(float a,float b,float c){return low(high(a,b),c);}
static inline vec move(const speed s,float dt){
 if(dt>0)return (vec){-dt*s.x,dt*s.y};
 return (vec){-dt*s.p,dt*s.q};
}
static inline float length2(vec v){return v.x*v.x+v.y*v.y;}
static inline float diff2(vec u,vec v){return sq(u.x-v.x)+sq(u.y-v.y);}
static inline float tone(float v){
 // Gentle display-light transform with a toe. The inverse is analytic.
 return v*(.081f+.919f*v);
}
static inline float inverse(float v){return (sqrtf(.006561f+3.676f*v)-.081f)/1.838f;}
static inline float lerp(float a,float b,float x){return a+(b-a)*x;}
static inline float binterp(float a,float b,float c,float d,float x,float y){
 return lerp(lerp(a,b,x),lerp(c,d,x),y);
}
static inline px sample(const px *in,int w,int h,float u,float v){
 u=range(u,0,w-1.001f); v=range(v,0,h-1.001f);
 int i=(int)u,j=(int)v;float a=u-i,b=v-j;
 const px *r=in+j*w+i;
 px o={binterp(r[0].b,r[1].b,r[w].b,r[w+1].b,a,b),
       binterp(r[0].g,r[1].g,r[w].g,r[w+1].g,a,b),
       binterp(r[0].r,r[1].r,r[w].r,r[w+1].r,a,b),
       r[(b>.5f)*w+(a>.5f)].z};
 return o;
}
static inline void cubic(float t,float *k){
 // Catmull-Rom weights
 float b=t*t*(1.f-t),a=t*(1.f-t)*(1.f-t);
 k[0]=-.5f*a;
 k[2]=t-.5f*a+b;k[3]=-.5f*b;
 // Partition of unity, including when the subpixel offset is tiny.
 k[1]=1.f-k[0]-k[2]-k[3];
}
static inline float adjunct(const u8 *src,const float *z,int w,int h,float u,float v,px current,px *to,float scale){
 if(!src || u<1 || v<1 || u>=w-2 || v>=h-2)return 0;
 int x=(int)u,y=(int)v;
 float zz=z[(int)(v+.5f)*w+(int)(u+.5f)];
 float different=fabsf(zz-current.z)/low(zz,current.z);
 if(different>.142f)return 0;
 float kx[4],ky[4];cubic(u-x,kx);cubic(v-y,ky);
 px val={0};
 for(int j=0;j<4;j++){
  const u8 *a=src+3*((j+y-1)*w+x-1);
  for(int i=0;i<4;i++){
   float k=kx[i]*ky[j];
   val.b+=k*a[i*3];val.g+=k*a[i*3+1];val.r+=k*a[i*3+2];
  }
 }
 float d=(fabsf(val.g-current.g)*.54f+fabsf(val.b-current.b)*.17f+fabsf(val.r-current.r)*.29f);
 float wt=scale*gate(1.37f-different*9.71f)/(1+sq(sq(d/18.35f)));
 to->b+=val.b*wt;to->g+=val.g*wt;to->r+=val.r*wt;
 return wt;
}
API void steady(int w,int h,int first,int last,const u8 *before,const u8 *now,const u8 *after,
 const float *zb,const float *zn,const float *za,const speed *vmap,px *out,float amount){
 for(int y=first;y<last;y++)for(int x=0;x<w;x++){
  int p=y*w+x; speed s=vmap[p];
  px a={now[p*3],now[p*3+1],now[p*3+2],zn[p]};
  px m=a;
  // Cycles R,G point back, B,A point away from the following exposure.
  // Reject disocclusions and strong colour changes in reflected glass.
  float z=1;
  if(a.z<8000.f){
   z+=adjunct(before,zb,w,h,x+s.x,y-s.y,a,&m,amount);
   z+=adjunct(after,za,w,h,x-s.p,y+s.q,a,&m,amount);
  }
  float r=1.f/(255.f*z);
  out[p]=(px){tone(gate(m.b*r)),tone(gate(m.g*r)),tone(gate(m.r*r)),a.z};
 }
}
static inline uint32_t hash(uint32_t x){
 x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;
}
static inline float fleck(uint32_t m){
 return ((m&1023)+((m>>10)&1023)+((m>>20)&1023))*(1.f/512.f)-2.99707f;
}
static inline uint16_t channel(float a){return (uint16_t)(gate(a)*65535+.5f);}
API void expose(int w,int h,int first,int last,int index,const px *image,const speed *vmap,
 const float *nearZ,uint16_t *out,float angle,float grain,float grade){
 for(int y=first;y<last;y++)for(int x=0;x<w;x++){
  int p=y*w+x;
  px base=image[p];speed s=vmap[p];
  vec ray={(s.x+s.p)*.5f,(s.y+s.q)*.5f};
  float length=sqrtf(length2(ray));
  float half=low(angle*.5f,19.f/(length+.01f));
  float extent=length*half;
  float nearest=nearZ[p];
  int edge=(nearest<base.z*.913f);
  speed occ=s;float oz=base.z;
  // At a discontinuity find the foreground object, including thin railings.
  // Evaluate its own exposure path. Do not drag the background over its edge.
  if(edge){
   for(int j=-8;j<=8;j+=2){
    int v=y+j;if(v<0||v>=h)continue;
    for(int i=-8;i<=8;i+=2){
     int u=x+i;if(u<0||u>=w)continue;
     int q=v*w+u;
     if(image[q].z>=oz*.997f)continue;
     speed a=vmap[q];
     float ex=sq(a.x)+sq(a.y);
     if(ex*half*half<sq(i)+sq(j)-3.f)continue;
     if(sq(a.x*i-a.y*j)<(sq(i)+sq(j)-1.27f)*ex)continue;
     oz=image[q].z;occ=a;
    }
   }
   edge=oz<base.z*.913f && (sq(s.x-occ.x)+sq(s.y-occ.y))*half*half>.55f;
   if(edge)extent=high(extent,low(17.f,sqrtf(sq(occ.x)+sq(occ.y))*half));
  }
  px sum=base;float wt=1;
  // Midpoint quadrature, slightly rounded shutter blades on fast sweeps.
  int taps=extent>.174f?(int)low(22,high(2,extent*1.44f+.81f)):0;
  if(half<.001f)taps=0;
  for(int i=1;i<=taps;i++){
   float k=i/(taps+.5f);
   float weight=1-.164f*k*k*k*k;
   for(int side=-1;side<=1;side+=2){
    float dt=side*half*k;vec r=move(s,dt);
    float u=range(x+r.x,0,w-1.001f),v=range(y+r.y,0,h-1.001f);
    px a=sample(image,w,h,u,v);
    int q=(int)(v+.5f)*w+(int)(u+.5f);
    float c=weight;
    int foreground=0;
    if(edge){
     vec fg=move(occ,dt);float l=x+fg.x,t=y+fg.y;
     if(l>=0 && t>=0 && l<w-1 && t<h-1){
      int idx=(int)(t+.5f)*w+(int)(l+.5f);
      if(image[idx].z<base.z*.92f && diff2(move(vmap[idx],dt),fg)<1.34f){
       a=sample(image,w,h,l,t);q=idx;
       foreground=1;
      }
     }
    }
    // A grazing edge may cross a corner in the centre exposure.
    if(!foreground && (a.z>base.z*1.134f || a.z<base.z*.889f)){
     float mismatch=diff2(r,move(vmap[q],dt));
     c*=.08f+.92f/(1.f+2.88f*mismatch);
    }
    sum.b+=a.b*c;sum.g+=a.g*c;sum.r+=a.r*c;wt+=c;
   }
  }
  float b=inverse(sum.b/wt),g=inverse(sum.g/wt),r=inverse(sum.r/wt);
  // Film stock. Neutral blacks, quiet cyan in the reflected light, soft
  // shoulder over the practicals. Use the native image in the sky.
  float l=.2126f*r+.7152f*g+.0722f*b;
  float rr=4*(sq((x+.5f-w*.5f)/w)+sq((y+.5f-h*.5f)/w));
  float lift=gate(1-2.247f*l);
  float cloud=gate((l-.563f)*3.3f);
  float bell=4*l*(1-l);
  float common=grade*(.009f*bell+.012f*lift-.0081f*cloud-l*.039f*rr*rr);
  float chroma=grade*(1.714f*lift+.522f*cloud)*bell;
  uint32_t n=hash(p+index*86253371u);
  float v=common+grain*fleck(n)*(.00118f+.00225f*bell);
  float sat=grade*(.039f-.064f*cloud);
  // RGB48 in memory, native little-endian.
  out[3*p]=channel(r+v-.0096f*chroma+sat*(r-l));
  out[3*p+1]=channel(g+v+.0037f*chroma+sat*(g-l));
  out[3*p+2]=channel(b+v+.0115f*chroma+sat*(b-l));
 }
}
