/* Epic Ceylon hero — Sri Lanka assembles from drifting particles, routes fly from Galle to Japan. */
(function(){
const cv=document.getElementById('scene');
if(!cv||!window.THREE)return;
const T=THREE,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let R;try{R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true})}catch(e){return}
R.setPixelRatio(Math.min(devicePixelRatio,2));
const S=new T.Scene(),C=new T.PerspectiveCamera(36,1,.1,100);C.position.set(0,0,10);

/* coastline (lon,lat), simplified */
const O=[[80.03,9.82],[80.23,9.83],[80.4,9.6],[80.6,9.45],[80.82,9.27],[80.95,8.95],[81.2,8.7],[81.23,8.55],[81.38,8.35],[81.57,7.95],[81.7,7.72],[81.82,7.42],[81.85,6.9],[81.7,6.55],[81.5,6.38],[81.33,6.22],[81.12,6.12],[80.8,6.02],[80.6,5.92],[80.45,5.96],[80.22,6.03],[80.1,6.14],[79.98,6.47],[79.95,6.62],[79.87,6.93],[79.83,7.2],[79.79,7.58],[79.8,8.0],[79.75,8.2],[79.88,8.55],[79.95,8.85],[80.1,9.25],[80.05,9.5],[79.9,9.68]];
const K=1.1,CX=80.78,CY=7.88,P=O.map(([x,y])=>[(x-CX)*K,(y-CY)*K]);
const inside=(x,y)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[d,e]=P[j];if((b>y)!=(e>y)&&x<(d-a)*(y-b)/(e-b)+a)c=!c}return c};
const height=(x,y)=>{const lx=x/K+CX,ly=y/K+CY;return Math.exp(-((lx-80.78)**2+(ly-6.95)**2)/.17)+.4*Math.exp(-((lx-80.6)**2+(ly-7.45)**2)/.22)};

const gx=(80.22-CX)*K,gy=(6.03-CY)*K;
const MAXD=Math.hypot(4.6,2.6);
const root=new T.Group();S.add(root);
const isl=new T.Group();root.add(isl);

/* island particles */
const N=innerWidth<700?7000:12000,pos=[],start=[],rnd=[],hh=[];
while(pos.length<N*3){const x=(Math.random()-.5)*2.6,y=(Math.random()-.5)*4.6;if(!inside(x,y))continue;const h=height(x,y);
 pos.push(x,y,h*.85);hh.push(h);
 const d=Math.hypot(x-gx,y-gy)/MAXD;rnd.push(Math.min(1,d*1.05+Math.random()*.06));
 const a=Math.random()*Math.PI*2,r=Math.random()*.12;
 start.push(gx+Math.cos(a)*r,gy+Math.sin(a)*r,.1+Math.random()*.1)}
const g=new T.BufferGeometry();
g.setAttribute('position',new T.Float32BufferAttribute(pos,3));
g.setAttribute('aStart',new T.Float32BufferAttribute(start,3));
g.setAttribute('aRand',new T.Float32BufferAttribute(rnd,1));
g.setAttribute('aH',new T.Float32BufferAttribute(hh,1));
const U={uT:{value:reduce?1:0},uTime:{value:0},uPR:{value:R.getPixelRatio()},uSize:{value:2.9},
 uLow:{value:new T.Color('#79aee8')},uHigh:{value:new T.Color('#e2338a')},uSweep:{value:new T.Color('#1f7fe0')}};
const mat=new T.ShaderMaterial({uniforms:U,transparent:true,depthWrite:false,
vertexShader:`attribute vec3 aStart;attribute float aRand;attribute float aH;
uniform float uT,uTime,uPR,uSize;varying float vH,vA,vS;
float eo(float x){return 1.-pow(1.-x,4.);}
void main(){
 float d=clamp((uT-aRand*.62)/.38,0.,1.);float e=eo(d);
 vec3 p=mix(aStart,position,e);
 p.z+=sin(e*3.1416)*(.35+aRand*1.1);
 float front=smoothstep(.12,0.,abs(uT*1.6-aRand))*(1.-step(1.,uT));
 float w=sin(position.x*3.+position.y*2.-uTime*1.3)*.035+sin(position.y*6.+uTime*.9)*.015;
 p.z+=w*e;
 float band=mod(uTime*.45,7.)-3.5;
 float s=smoothstep(.35,0.,abs(position.y-band))*e;
 p.z+=s*.12;
 vH=aH;vA=e;vS=max(s,front);
 vec4 mv=modelViewMatrix*vec4(p,1.);
 gl_PointSize=uSize*uPR*(.75+aH*.8+s*1.2)*(9./-mv.z);
 gl_Position=projectionMatrix*mv;}`,
fragmentShader:`uniform vec3 uLow,uHigh,uSweep;varying float vH,vA,vS;
void main(){vec2 c=gl_PointCoord-.5;float r=length(c);if(r>.5)discard;
 float a=smoothstep(.5,.1,r);
 vec3 col=mix(uLow,uHigh,clamp(vH*1.15+.05,0.,1.));col=mix(col,uSweep,vS*.75);
 gl_FragColor=vec4(col,a*(.25+.75*vA));}`});
isl.add(new T.Points(g,mat));

/* coastline that draws itself */
const GI=20,PR=P.slice(GI).concat(P.slice(0,GI));
const cl=PR.concat([PR[0]]).map(([x,y])=>new T.Vector3(x,y,.01));
const cg=new T.BufferGeometry().setFromPoints(cl);
const cp=[],NL=cl.length-1;for(let i=0;i<cl.length;i++)cp.push(Math.min(i,NL-i)/(NL/2));cg.setAttribute('aP',new T.Float32BufferAttribute(cp,1));
const coastU={uDraw:{value:reduce?1:0}};
isl.add(new T.Line(cg,new T.ShaderMaterial({uniforms:coastU,transparent:true,
 vertexShader:`attribute float aP;varying float vP;void main(){vP=aP;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform float uDraw;varying float vP;void main(){if(vP>uDraw)discard;gl_FragColor=vec4(.84,.16,.5,.55);}`})));

/* Galle pin + rings */
const G0=new T.Vector3(gx,gy,.1);
const pin=new T.Mesh(new T.SphereGeometry(.06,24,24),new T.MeshBasicMaterial({color:'#1f86e0'}));pin.position.copy(G0);isl.add(pin);
const rings=[0,1].map(()=>{const m=new T.Mesh(new T.RingGeometry(.1,.125,56),new T.MeshBasicMaterial({color:'#1f86e0',transparent:true,side:T.DoubleSide,depthWrite:false}));m.position.copy(G0);isl.add(m);return m});

/* routes to Japan: comet trails */
const routes=[[1.4,1.8,3.0, 3.6,4.2,2.8, 6.2,6.4,.5],[2.2,1.2,2.4, 4.4,3.3,2.2, 7.2,5.4,.2],[.8,2.4,3.4, 2.8,5.2,3.0, 5.0,7.4,.6]].map((c,i)=>{
 const cu=new T.CubicBezierCurve3(G0.clone(),new T.Vector3(gx+c[0],gy+c[1],c[2]),new T.Vector3(c[3],c[4],c[5]),new T.Vector3(c[6],c[7],c[8]));
 const pts=cu.getPoints(160),rg=new T.BufferGeometry().setFromPoints(pts),ap=pts.map((_,k)=>k/160);
 rg.setAttribute('aP',new T.Float32BufferAttribute(ap,1));
 const u={uTime:{value:0},uOff:{value:i*.33},uCol:{value:new T.Color(i===1?'#1f86e0':'#d9267f')}};
 isl.add(new T.Line(rg,new T.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,
  vertexShader:`attribute float aP;varying float vP;void main(){vP=aP;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:`uniform float uTime,uOff;uniform vec3 uCol;varying float vP;
   void main(){float h=fract(uTime*.16+uOff)*1.3;float d=h-vP;float c=d>0.?exp(-d*9.):0.;
   gl_FragColor=vec4(uCol,.10+c*.9);}`})));
 const head=new T.Mesh(new T.SphereGeometry(.045,14,14),new T.MeshBasicMaterial({color:u.uCol.value,transparent:true}));isl.add(head);
 return {cu,u,head};
});

/* soft ocean of dots */
const og=[],GN=64;for(let i=0;i<GN;i++)for(let j=0;j<GN;j++)og.push((i/GN-.5)*16,(j/GN-.5)*16,-.4);
const ogeo=new T.BufferGeometry();ogeo.setAttribute('position',new T.Float32BufferAttribute(og,3));
const OU={uTime:{value:0},uPR:U.uPR,uCol:{value:new T.Color('#9cc3ec')}};
isl.add(new T.Points(ogeo,new T.ShaderMaterial({uniforms:OU,transparent:true,depthWrite:false,
 vertexShader:`uniform float uTime,uPR;varying float vF;void main(){vec3 p=position;float d=length(p.xy);
  p.z+=sin(d*1.6-uTime*1.2)*.07;vF=1.-smoothstep(3.,8.,d);
  vec4 mv=modelViewMatrix*vec4(p,1.);gl_PointSize=1.6*uPR*(9./-mv.z);gl_Position=projectionMatrix*mv;}`,
 fragmentShader:`uniform vec3 uCol;varying float vF;void main(){vec2 c=gl_PointCoord-.5;if(length(c)>.5)discard;gl_FragColor=vec4(uCol,.55*vF);}`})));

/* springs for pointer (velocity springs) */
const sp={x:0,y:0,vx:0,vy:0,tx:0,ty:0};
addEventListener('pointermove',e=>{sp.tx=e.clientX/innerWidth-.5;sp.ty=e.clientY/innerHeight-.5},{passive:true});
let scrollP=0;addEventListener('scroll',()=>{scrollP=Math.min(1,scrollY/(cv.clientHeight||1))},{passive:true});

const tag=document.querySelector('.route-tag'),v=new T.Vector3();
let wide=true;
const size=()=>{const w=cv.clientWidth,h=cv.clientHeight;if(!w||!h)return;R.setSize(w,h,false);C.aspect=w/h;C.updateProjectionMatrix();
 wide=w>920;root.position.set(wide?2.4:0,wide?-.15:.1,0);root.scale.setScalar(wide?1:Math.min(1.05,w/430*.95))};
new ResizeObserver(size).observe(cv);size();

let vis=true;new IntersectionObserver(([e])=>{vis=e.isIntersecting}).observe(cv);
const t0=performance.now();
function frame(now){
 const t=(now-t0)/1000;
 U.uTime.value=t;OU.uTime.value=t;
 if(!reduce){U.uT.value=Math.min(1,Math.max(0,(t-.5)/3));coastU.uDraw.value=Math.min(1,Math.max(0,(t-.7)/2.8));pin.scale.setScalar(Math.min(1,t*3)*(1+Math.max(0,.6-t)*2))}
 // spring physics
 sp.vx+=(sp.tx-sp.x)*.04;sp.vy+=(sp.ty-sp.y)*.04;sp.vx*=.86;sp.vy*=.86;sp.x+=sp.vx;sp.y+=sp.vy;
 root.rotation.x=-.72-sp.y*.25-scrollP*.35;
 root.rotation.y=sp.x*.45;
 root.rotation.z=Math.sin(t*.22)*.12;
 root.position.z=Math.sin(t*.7)*.1-scrollP*1.2;
 rings.forEach((m,i)=>{const k=(t*.6+i*.5)%1;m.scale.setScalar(1+k*2.6);m.material.opacity=(1-k)*.9});
 const ready=U.uT.value>.95;
 routes.forEach(r=>{r.u.uTime.value=ready?t:0;const h=Math.min(.999,(t*.16+r.u.uOff.value)%1*1.3);r.head.visible=ready&&h<1;r.head.position.copy(r.cu.getPoint(Math.min(h,1)))});
 R.render(S,C);
 if(tag){ // label pinned to Galle
  pin.getWorldPosition(v);v.project(C);
  tag.style.transform=`translate(${(v.x*.5+.5)*cv.clientWidth-(wide?tag.offsetWidth+22:-16)}px,${(-v.y*.5+.5)*cv.clientHeight-14}px)`;
  tag.classList.toggle('on',ready);
 }
}
if(reduce){U.uT.value=1;frame(performance.now()+4000);return}
(function loop(now){if(vis&&!document.hidden)frame(now);requestAnimationFrame(loop)})(performance.now());
})();
