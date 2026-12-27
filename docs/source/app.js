import * as THREE from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
const D=window.DATA,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const isD=()=>'DEF'.includes(cur[1]);let cur='2F',view='ph',photo=false;
const rings=p=>p.map(r=>'M'+r.map(c=>c[0]+' '+(-c[1])).join('L')+'Z').join('');
const P=(polys,cls,x='')=>polys&&polys.length?`<path class="${cls}" fill-rule="evenodd" d="${polys.map(rings).join('')}" ${x}/>`:'';
const one=p=>[[p]].map(rings).join('');
const cen=q=>{const n=q.length-1;return [q.slice(0,n).reduce((a,c)=>a+c[0],0)/n,q.slice(0,n).reduce((a,c)=>a+c[1],0)/n]};
const T=(x,y,t,c='',r=0)=>`<text class="${c}" transform="translate(${x} ${-y}) rotate(${r})">${t}</text>`;
function tree(t,c){const con=t[3];return `<g class="${c}"><circle cx="${t[0]}" cy="${-t[1]}" r="${t[2]||1.7}"/>${con?'':`<circle class="in" cx="${t[0]-.3}" cy="${-t[1]-.3}" r="${(t[2]||1.7)*.6}"/>`}<circle class="tr" cx="${t[0]}" cy="${-t[1]}" r=".22"/></g>`}
function carG(q){let a=q[0],b=q[1],c=q[2];const e1=[b[0]-a[0],b[1]-a[1]],e2=[c[0]-b[0],c[1]-b[1]],l1=Math.hypot(...e1),l2=Math.hypot(...e2);const v=l1>l2?e1:e2,m=cen(q);return [m,Math.atan2(v[1],v[0])]}
function dim(x1,y1,x2,y2,t,dx=0,dy=0){return `<g class="dim"><path d="M${x1} ${-y1}L${x2} ${-y2}"/><circle cx="${x1}" cy="${-y1}" r=".16"/><circle cx="${x2}" cy="${-y2}" r=".16"/>${T((x1+x2)/2+dx,(y1+y2)/2+dy,t)}</g>`}
function bk(p){const x=p[0].map(c=>c[0]),y=p[0].map(c=>c[1]),a=Math.min(...x),b=Math.max(...x),c=Math.min(...y),d=Math.max(...y);let h=`<path class="bikes" d="${rings(p)}"/>`;if(b-a>d-c)for(let u=a+.5;u<b;u+=1)h+=`<path class="hoop" d="M${u} ${-(c+.5)}V${-(d-.5)}"/>`;else for(let u=c+.5;u<d;u+=1)h+=`<path class="hoop" d="M${a+.5} ${-u}H${b-.5}"/>`;return h}
const bcx=()=>cen(D.L[cur].bay[0][0])[0];
function plots(){return Object.entries(D.plots).map(([k,v])=>v.map(p=>`<path class="plot" d="${rings(p)}"/>`).join('')).join('')+T(-3.2,20.1,'plot 133/1','lb pl')+T(8.2,20.1,'plot 133/4','lb pl')+T(24.5,17.5,'plot 133/3 (no. 26)','lb pl')+T(70,9.9,'plot 133/4','lb pl')}
const edges=L=>L.lane.flatMap(p=>{const r=p[0],o=[];for(let i=1;i<r.length;i++){const a=r[i-1],b=r[i];if(a[0]<-19.3&&b[0]<-19.3||a[1]<-12.5&&b[1]<-12.5)continue;o.push([a,b])}return o});
function road(L){const c=Math.cos(29*Math.PI/180),n=Math.sin(29*Math.PI/180),f=[45.5+2.5*n,11.75+2.5*c],al=(t,o)=>[f[0]+c*t+n*o,f[1]-n*t+c*o],q=Math.hypot(1,.1115),at=(t,o)=>[65.7+t/q+.1115/q*o,6.88-.1115/q*t+o/q],d=(p,r,t,x,y)=>dim(p[0],p[1],r[0],r[1],t,x,y);
 return `<path class="kerb" d="${edges(L).map(([a,b])=>`M${a[0]} ${-a[1]}L${b[0]} ${-b[1]}`).join('')}"/>`+d([-9,17.42],[-9,21.25],'3.8',1.5,-.4)+d([4.6,16.25],[4.6,21.25],'5.0',1.5,-.4)+d(al(8,0),al(8,3.5),'3.5',1.2,-.9)+d(at(9,0),at(9,3),'3.0',1.5,-.4)+d([95.96,-8.5],[99.36,-8.5],'3.4',0,.55)}
function plan(){
 const L=D.L[cur],sc=cur[0],A=cur[1]=='A',C=cur[1]=='C';let h='';
 h+=`<defs><pattern id="gp" width=".5" height=".5" patternUnits="userSpaceOnUse"><rect width=".5" height=".5" fill="#a9c58e"/><rect x=".05" y=".05" width=".3" height=".3" fill="#d6dbcf"/></pattern>
 <pattern id="sett" width="1" height=".34" patternUnits="userSpaceOnUse"><rect width="1" height=".34" fill="#d08f7a"/><path d="M0 0L.5 .5L1 0M0 .34L.5 .84L1 .34M0 -.34L.5 .16L1 -.34M0 0V.34M.5 0V.34" fill="none" stroke="#b9745f" stroke-width=".05"/></pattern>
 <pattern id="slab" width="1" height="1" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="#f1e6cf"/><path d="M0 0H1M0 .5H1M0 0V.5M.5 .5V1" stroke="#e0d0b0" stroke-width=".04"/></pattern>
 <clipPath id="cp"><rect x="-27" y="-29" width="133" height="46"/></clipPath></defs><g clip-path="url(#cp)"><rect x="-27" y="-29" width="133" height="46" fill="#e6eae3"/>
 <rect x="-27" y="-29" width="6.8" height="46" fill="#d3d7d3"/><rect x="-27" y="12.7" width="133" height="5" fill="#dcdeda"/>`;
 if(photo) h+=`<image href="${window.PHOTO}" x="-26" y="-27" width="132" height="41" preserveAspectRatio="none"/>`;
 const o=photo?'opacity=".55"':'';
 h+=`<g ${o}>`;
 h+=P(L.green,'green')+P(L.beds,'bed')+P(L.lane,'lane')+P(L.walk,'walk')+P(L.terr,'terr');
 if(L.rain) h+=`<ellipse class="rain" cx="${L.rain[0]}" cy="${-L.rain[1]}" rx="${L.rain[2]}" ry="${L.rain[3]}"/>`;
 h+=P(L.hedge,'hedge');
 h+=P(L.apron||[],'apron');
 for(const [k,q] of L.stalls){h+=`<path class="stall ${k}" d="${one(q)}"/>`;const [m,a]=carG(q);
  h+=`<g class="car" transform="translate(${m[0]} ${-m[1]}) rotate(${-a*180/Math.PI})"><rect x="-2.15" y="-.88" width="4.3" height="1.76" rx=".45"/><rect class="g" x="-1.2" y="-.72" width="2.2" height="1.44" rx=".3"/></g>`; if(k=='a')h+=T(m[0],m[1]-.45,'♿︎','acc')}
 h+=P(L.bay,'bay')+L.bikes.map(bk).join('')+P(L.ivy,'ivy')+P(L.well,'well');
 h+='</g>';
 for(const b of D.nb) h+=`<path class="bld ${/^(2\d|22A|Mieros)/.test(b[0])?'own':''}" d="${one(b[2])}" ${photo?'opacity=".35"':''}/>`;
 for(const b of L.blds) h+=`<path class="gar" d="${rings(b)}"/>`;
 for(const b of D.steps.filter((_,i)=>cur!='2F'||i==1||i==3)) h+=`<path class="step" d="${rings(b)}"/>`;
 if(!photo) for(const t of D.neigh) h+=tree(t,'t nb');
 for(const t of L.kept) h+=tree(t,'t old');
 for(const t of L.lost) h+=`<g class="t lost"><circle cx="${t[0]}" cy="${-t[1]}" r="${t[2]}"/><path d="M${t[0]-.7} ${-t[1]-.7}l1.4 1.4m0 -1.4l-1.4 1.4"/></g>`;
 for(const t of L.new) h+=tree([t[0],t[1],1.7],'t new');
 h+=`<g class="pipes">${D.pipes.map(p=>`<path d="M${p.map(c=>c[0]+' '+-c[1]).join('L')}"/>`).join('')}</g>`;
 h+=P(D.site,'site');
 h+=`<path class="flow" marker-mid="" d="M${L.path.map(c=>c[0]+' '+-c[1]).join('L')}"/>`;
 let acc=0,next=5;for(let i=1;i<L.path.length;i++){const a=L.path[i-1],b=L.path[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);while(next<=acc+l&&l>0){const f=(next-acc)/l,x=a[0]+(b[0]-a[0])*f,y=a[1]+(b[1]-a[1])*f;h+=`<path class="arr" transform="translate(${x} ${-y}) rotate(${-Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI})" d="M-.6 -.55L.6 0L-.6 .55"/>`;next+=13}acc+=l}
 if(L.terr.length){for(let i=0;i<4;i++){const x=-18+i*2.8;h+=`<g class="tbl"><circle cx="${x}" cy="-14.4" r="1"/><circle class="i" cx="${x}" cy="-14.4" r=".4"/></g>`}h+=T(-13.7,11.4,'Café terrace','lb w')+T(-13.7,10,'substation below','lb s w')}
 else {h+=T(-16,15.4,'i1','lb w')+T(-11,14.9,'t1','lb w')+T(12,14.1,'t1 garages','lb w')}
 h+=T(-10,-6.5,'Mierosławskiego 19','lb b')+T(9.2,-6.5,'28','lb b')+T(27.6,-6.5,'26','lb b')+T(46.2,-6.5,'24','lb b')+T(64.8,-6.5,'22A','lb b')+T(83.6,-6.5,'22','lb b')+T(-9,26,'Mierosławskiego 17','lb b')+T(43,26.7,'Mierosławskiego 11A','lb b')+T(103,-6,'Plac Inwalidów 10','lb b',90);
 h+=T(-23.6,4,'ul. Mierosławskiego','lb st',-90)+T(40,-15.4,'ul. Mickiewicza','lb st')+T(isD()?38:48,cur=='2F'?.95:isD()?2.2:1,'Walkway','lb');
 const by=L.bay[0][0],bc=cen(by);h+=T(bc[0],bc[1]-.45,isD()?'Delivery':'Courier · taxi bay','lb s');
 if(L.rain)h+=T(L.rain[0],L.rain[1]-.4,'rain garden','lb s');
 h+=(isD()?T(62.3,3.7,'lawn','lb s')+T(87.6,3.1,'lawn','lb s')+(cur=='2F'?road(L):dim(80,5.35,80,8.4,'3.0',1.5,-.4)):'')+plots()+T(-23.6,20,'IN','lb io')+T(97.8,-15.4,'OUT','lb io');
 const ay=A?[16.3,21.3]:C?[15.55,19.6]:cur[1]=='F'?[14.25,19.25]:cur[1]=='E'?[14.25,19.55]:isD()?[14.25,19.3]:[11.3,16.3]; h+=dim(C?33.4:(cur[1]>'D'?32.6:isD()?17.2:44.6),ay[0],C?33.4:(cur[1]>'D'?32.6:isD()?17.2:44.6),ay[1],C?'4.0':cur[1]=='E'?'5.3':'5.0',1.4,-.3)+(isD()?(cur=='2F'?dim(19,.74,19,1.94,'1.2',1.5,-.3):dim(19,1.15,19,2.36,'1.2',1.5,-.4))+T(bcx(),8.6,cur=='2F'?'6.1 m':'3.6 m','lb s'):dim(69.2,0,69.2,2.62,'2.6',1.4,-.4));
 if(A)h+=dim(20,0,20,11.3,'11.3 m to windows',0,-2.9);if(C)h+=dim(23.6,0,23.6,9.97,'10 m to windows',0,-1.6);
 h+=`<g class="na" transform="translate(101 -24) rotate(-60.95)"><path d="M0 2.4L0 -2.4M-.8 -1.1L0 -2.6L.8 -1.1"/>${'<text y="-3.1">N</text>'}</g><g class="sb" transform="translate(76 14.6)"><path d="M0 0H20M0 -.5V.5M10 -.5V.5M20 -.5V.5"/><text x="0" y="-.9">0</text><text x="10" y="-.9">10</text><text x="20" y="-.9">20 m</text></g></g>`;
 $('#plan').innerHTML=h;
}
// 3D
let R,scene,cam,ctl,grp;
const shp=p=>{const s=new THREE.Shape(p[0].map(c=>new THREE.Vector2(c[0],c[1])));for(const r of p.slice(1))s.holes.push(new THREE.Path(r.map(c=>new THREE.Vector2(c[0],c[1]))));return s};
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.95,...o});
let _bk;function brickM(){if(!_bk){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d'),u=64,K=['#9c5a48','#8c4e40','#a86650','#7d4a41','#94523f','#6f5a58'];let n=7;const r=()=>(n=(n*16807)%2147483647)/2147483647;x.fillStyle='#4a3f36';x.fillRect(0,0,512,512);for(let i=-8;i<16;i++)for(let j=-8;j<16;j++){const k=((i-j)%8+8)%8;if(k!=0&&k!=7)continue;n=((i+8)%8*8+(j+8)%8)*(k?131:71)+99;r();x.fillStyle=K[r()*6|0];k?x.fillRect(i*u+3,j*u+3,u-6,4*u-6):x.fillRect(i*u+3,j*u+3,4*u-6,u-6)}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(1/1.2,1/1.2);t.rotation=Math.PI/4;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;_bk=M(0xffffff,{map:t})}return _bk}
function ext(p,h,mat,y=0){const g=new THREE.ExtrudeGeometry(shp(p),{depth:h,bevelEnabled:false});g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,mat);m.position.y=y;m.castShadow=h>.25;m.receiveShadow=true;grp.add(m);return m}
function box3(w,h,d,mat,x,y,z,r=0,par=grp){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);m.position.set(x,y,z);m.rotation.y=r;m.castShadow=m.receiveShadow=true;par.add(m);return m}
const rnd=i=>{const x=Math.sin(i*127.1)*43758.5;return x-Math.floor(x)};
function tree3(t,h,col,con){const r=t[2]||1.7,x=t[0],z=-t[1];const tr=new THREE.Mesh(new THREE.CylinderGeometry(.13+r*.03,.18+r*.04,h*.6,7),M(0x6d5a48));tr.position.set(x,h*.3,z);tr.castShadow=true;grp.add(tr);const mt=M(col,{flatShading:true});
 if(con){for(let i=0;i<3;i++){const c=new THREE.Mesh(new THREE.ConeGeometry(r*(1-i*.25),h*.42,9),mt);c.position.set(x,h*(.32+i*.24),z);c.castShadow=true;grp.add(c)}return}
 for(let i=0;i<7;i++){const q=i?r*.62:r*.8,a=i*1.05;const c=new THREE.Mesh(new THREE.IcosahedronGeometry(q,1),mt);c.position.set(x+(i?Math.cos(a)*r*.5:0),h*.72+(i?(rnd(i+x)-.5)*r*.8:r*.3),z+(i?Math.sin(a)*r*.5:0));c.castShadow=true;grp.add(c)}}
function windows(b,h,own){const q=b[2],mat=M(0x44545c,{roughness:.4}),fl=Math.round(h/3.4),pts=[];
 const cw=q.reduce((a,c,i)=>{const d=q[(i+1)%q.length];return a+(c[0]*d[1]-d[0]*c[1])},0)>0?1:-1;
 for(let i=0;i<q.length;i++){const a=q[i],c=q[(i+1)%q.length],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l<5)continue;if(own&&Math.abs(a[0]-c[0])<.6&&l>11&&a[0]>-15&&a[0]<92)continue;const n=Math.floor(l/2.9);for(let k=0;k<n;k++)for(let f=0;f<fl;f++){const u=(k+.5)/n;{const p=[a[0]+(c[0]-a[0])*u,(f+.58)*h/fl,a[1]+(c[1]-a[1])*u,Math.atan2(c[1]-a[1],c[0]-a[0])];pts.push(p);if(Math.abs(p[2])<.1)WP.push(p)}}}
 const im=new THREE.InstancedMesh(new THREE.BoxGeometry(1.35,1.45,.12),mat,pts.length),o=new THREE.Object3D();pts.forEach((p,i)=>{o.position.set(p[0],p[1],-p[2]);o.rotation.y=p[3];o.updateMatrix();im.setMatrixAt(i,o.matrix)});grp.add(im)}

// Mickiewicza 22-28, modelled from the 2018 facade project for no. 26 (sheets PR-11, PB-21B, PB-22, PB-23, PB-31, PB-41, PB-43); metres from the building axis / pavement
const AX=[9.2,27.7,46.2,64.8,83.6],EV=14.86,RD=16.28,BD=12.6;
let ivyOn=true;const WP=[];
const REAR=[];for(const y of[2.9,6.18,9.26,12.37])for(const o of[-6.73,6.73])REAR.push([o,y,2.26,1.73,3]);for(const y of[2.9,6.18,9.26,12.37])for(const o of[-3.17,3.17])REAR.push([o,y,1.55,1.73,2]);for(const y of[4.41,7.69,10.77])REAR.push([0,y,1.5,1.5,2]);REAR.push([0,13.62,1.5,.98,1]);
function brickTex(w,h,v){const c=document.createElement('canvas');c.width=128;c.height=128;const g=c.getContext('2d');g.fillStyle='#a89a8c';g.fillRect(0,0,128,128);const cs=['#5e2114','#6a2718','#551c10','#642416'];let k=0;if(v)for(let i=0;i<8;i++)for(let j=0;j<2;j++){g.fillStyle=cs[(k++*7+i)%4];g.fillRect(i*16+1,j*64+1,14,62)}else for(let j=0;j<8;j++)for(let i=-1;i<2;i++){g.fillStyle=cs[(k++*5+j)%4];g.fillRect(i*64+(j%2?32:0)+1,j*16+1,62,14)}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(w/.56,h/.56);t.anisotropy=8;return new THREE.MeshStandardMaterial({map:t,roughness:.75})}
function inst(list,mat,cast=true){if(!list.length)return;const m=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),mat,list.length),o=new THREE.Object3D();list.forEach((b,i)=>{o.position.set(b[0],b[1],b[2]);o.scale.set(b[3],b[4],b[5]);o.updateMatrix();m.setMatrixAt(i,o.matrix)});m.castShadow=cast;m.receiveShadow=true;grp.add(m)}
function mick(){
 const gl=[],wh=[],zn=[],br=[],cr=[],bk=[],gy=[],dk=[],tz=[];
 const win=(x,y,z,w,h,n,sd,fr=wh,sill=true)=>{gl.push([x,y,z+sd*.015,w-.1,h-.1,.05]);const f=z+sd*.045,t=.09;fr.push([x,y+h/2-t/2,f,w,t,.07],[x,y-h/2+t/2,f,w,t,.07],[x-w/2+t/2,y,f,t,h,.07],[x+w/2-t/2,y,f,t,h,.07]);for(let i=1;i<n;i++)fr.push([x-w/2+w*i/n,y,f,.15,h,.07]);if(sill)zn.push([x,y-h/2-.03,z+sd*.08,w+.08,.05,.18])};
 const wall=M(0xeee3d1),top=M(0x5c6164);
 [[0,18.4],[18.4,36.95],[36.95,55.4],[55.4,74.2],[74.2,93]].forEach(([x0,x1],n)=>{const a=AX[n],w=x1-x0;
  box3(w,EV,BD,wall,(x0+x1)/2,EV/2,BD/2);
  const r=new THREE.Shape([[0,0],[BD+.5,0],[BD/2+.25,RD-EV]].map(p=>new THREE.Vector2(...p))),rg=new THREE.ExtrudeGeometry(r,{depth:w,bevelEnabled:false});rg.rotateY(-Math.PI/2);const rm=new THREE.Mesh(rg,top);rm.position.set(x1,EV+.02,-.25);rm.castShadow=true;grp.add(rm);
  zn.push([(x0+x1)/2,EV-.02,-.24,w,.13,.16],[(x0+x1)/2,EV-.02,BD+.24,w,.13,.16]);cr.push([(x0+x1)/2,EV-.16,-.08,w,.14,.16],[(x0+x1)/2,EV-.16,BD+.08,w,.14,.16]);
  for(const z of[-.07,BD+.07]){zn.push([x0+.12,8.6,z,.12,12.4,.12]);dk.push([x0+.12,1.2,z,.14,2.4,.14])}
  const p1=brickTex(w,.53),q=new THREE.Mesh(new THREE.BoxGeometry(w,.53,.05),p1);q.position.set((x0+x1)/2,.265,-.025);q.receiveShadow=true;grp.add(q);
  const q2=new THREE.Mesh(new THREE.BoxGeometry(w,.68,.05),brickTex(w,.68));q2.position.set((x0+x1)/2,.34,BD+.025);grp.add(q2);
  // courtyard side
  for(const[o,y,ww,h,k]of REAR)win(a+o,y,0,ww,h,k,-1);
  for(const[o,ww,k]of[[-7.38,.8,1],[-5.96,.8,1],[-3.17,.8,1],[3.17,1.33,2],[5.96,.8,1],[7.38,.8,1]]){win(a+o,.31,-.05,ww,.4,k,-1,br,false);cr.push([a+o,.07,-.1,ww+.18,.12,.12])}
  for(const s of[-1,1]){gy.push(...[2.45,5.7,8.8,11.9].flatMap(y=>[[a+s*8.3,y,-.01,.11,.11,.03],[a+s*6.75,y-.87,-.01,.11,.11,.03]]));gy.push([a+s*1.12,8.9,-.006,.02,11.6,.02])}
  for(const s of[-1,1]){const j=new THREE.Mesh(new THREE.BoxGeometry(.33,2.86,.3),brickTex(.33,2.86));j.position.set(a+s*.955,1.43,-.15);j.castShadow=true;grp.add(j)}
  const li=new THREE.Mesh(new THREE.BoxGeometry(1.58,.32,.3),brickTex(1.58,.32,1));li.position.set(a,2.7,-.15);grp.add(li);
  br.push([a,1.27,-.06,1.58,2.54,.06]);dk.push([a-.28,1.27,-.1,.03,2.5,.02],[a-.16,1.3,-.15,.04,.95,.04]);gl.push([a+.22,1.4,-.1,.33,1.24,.02]);for(const y of[1.17,1.6])br.push([a+.22,y,-.115,.4,.04,.02]);
  cr.push([a,2.93,-.5,2.28,.08,1]);const cs=new THREE.Shape([[-1.16,0],[1.16,0],[1.16,.08],[0,.3],[-1.16,.08]].map(p=>new THREE.Vector2(...p)));const cg=new THREE.Mesh(new THREE.ExtrudeGeometry(cs,{depth:1.05,bevelEnabled:false}),M(0x6b7073,{roughness:.5}));cg.position.set(a,2.97,-1.05);cg.castShadow=true;grp.add(cg);
  tz.push([a,.1,-.43,2.24,.06,.26],[a,.1,-.15,1.58,.06,.3]);gy.push([a+1.45+.35,2.45,-.08,.16,.28,.14]);
  // street side
  const F=BD;for(const y of[2.81,6.09,9.18,12.29])for(const o of[-6.25,-2.91,2.91,6.25])win(a+o,y,F,2.27,1.73,3,1);
  for(const o of[-6.9,-5.55,-3.55,-2.2,2.2,3.55,5.55,6.9])win(a+o,.44,F+.05,.86,.5,1,1,br,false);
  for(const b of[4.16,7.24,10.35]){cr.push([a,b+.5,F+1,5.35,1.02,.1],[a,b+.1,F+.52,5.35,.2,1.04],[a,b+1.75,F+.5,.1,1.7,1]);zn.push([a,b+1.03,F+1,5.38,.04,.16]);for(let i=1;i<8;i++)gy.push([a-2.675+i*.669,b+.5,F+1.055,.03,1,.02]);for(const y of[1.12,1.24])bk.push([a,b+y,F+1,5.36,.03,.03]);for(const s of[-1,1])for(let i=0;i<7;i++)bk.push([a+s*2.67,b+.22+i*.17,F+.5,.03,.03,1])}
  cr.push([a-.77,1.97,F+.08,.24,3.95,.16],[a+.77,1.97,F+.08,.24,3.95,.16],[a,3.86,F+.08,1.78,.18,.16]);br.push([a,1.25,F+.03,1.3,2.5,.06]);for(let i=0;i<3;i++)gl.push([a,2.78+i*.37,F+.05,1.24,.31,.04]);for(let i=0;i<4;i++)br.push([a,2.59+i*.37,F+.06,1.3,.06,.06]);gl.push([a+.06,1.4,F+.07,.33,1.24,.02]);tz.push([a,.05,F+.17,2.11,.1,.3]);
  // chimneys
  for(const[o,ww,t,z]of[[6.88,.77,16.78,7.4],[1.99,1.1,16.78,7.4],[-1.93,1.1,16.78,7.4],[-6.84,.77,16.78,7.4],[1.81,.6,16.59,3.4],[-1.82,.6,16.59,3.4]]){cr.push([a+o,t-.6,z,ww,1.2,.6]);gy.push([a+o,t,z,ww+.1,.1,.7])}
  cr.push([x0,16.1,BD/2,.3,1.5,BD*.55]);gy.push([x0,16.88,BD/2,.4,.08,BD*.55+.1]);
 });
 inst(gl,M(0x5b6d76,{roughness:.15,metalness:.25}),false);inst(wh,M(0xf5f4ef,{roughness:.6}));inst(zn,M(0x6b7073,{roughness:.5}));inst(br,M(0x5a3110,{roughness:.6}));inst(cr,M(0xefe5d4));inst(bk,M(0x1c1e1f,{roughness:.5}));inst(gy,M(0x8f8f8a));inst(dk,M(0x35393b));inst(tz,M(0xbdb8ae));
}
function ivy(L){if(!L.ivy||!L.ivy.length||!ivyOn)return;const P=[],hit=(x,y)=>{if(y>13.9||y<.55)return 1;for(const a of AX){if(Math.abs(x-a)<1.3&&y<14)return 1;for(const[o,wy,w,h]of REAR)if(Math.abs(x-a-o)<w/2+.22&&Math.abs(y-wy)<h/2+.24)return 1}for(const p of WP)if(Math.abs(x-p[0])<.95&&Math.abs(y-p[1])<1)return 1;return 0};
 let k=0;const vg=x=>8.2+3.6*Math.sin(x*.33+1)+2.6*Math.sin(x*.83+2)+1.7*Math.sin(x*1.9)+.9*Math.sin(x*5.3),gap=(x,y)=>Math.sin(x*1.9+1.7*Math.sin(y*1.1))*Math.sin(y*1.5+1.3*Math.sin(x*1.2));
 for(let x=-7;x<92.6;x+=.24){const H=Math.min(13.9,Math.max(3,vg(x)));for(let y=.6;y<H;y+=.24){k++;const u=x+(rnd(k)-.5)*.3,v=y+(rnd(k+.5)-.5)*.3;if(hit(u,v)||gap(u,v)<-.85+.5*v/H||rnd(k+.2)<.04+.5*Math.pow(v/H,6))continue;P.push([u,v,-.05,0])}}
 const m=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(.30,0),new THREE.MeshStandardMaterial({roughness:.95,flatShading:true}),P.length),o=new THREE.Object3D(),c=new THREE.Color(),C=[0x4f7d3a,0x5d8c44,0x466f35,0x6f9650,0x7a8a3c];
 P.forEach((p,i)=>{o.position.set(p[0],p[1],p[2]);o.rotation.set(0,0,rnd(i)*3);const s=.8+rnd(i+.3)*.5;o.scale.set(p[3]?.35:s,s,p[3]?s:.35);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,c.set(C[Math.floor(rnd(i+.7)*5)]))});m.receiveShadow=true;grp.add(m)}
function build3(){
 if(!R){R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,canvas:$('#c3')});R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.setPixelRatio(Math.min(2,devicePixelRatio));
  scene=new THREE.Scene();scene.background=new THREE.Color(0xdfe9ec);cam=new THREE.PerspectiveCamera(38,2,1,600);cam.position.set(8,62,-88);ctl=new OrbitControls(cam,R.domElement);ctl.target.set(35,0,-7);ctl.maxPolarAngle=1.5;ctl.minDistance=8;ctl.maxDistance=220;ctl.update();ctl.addEventListener('change',draw3);
  scene.add(new THREE.HemisphereLight(0xffffff,0x9aa88c,1.7));const s=new THREE.DirectionalLight(0xfff2dc,2.5);s.position.set(95,95,-75);s.target.position.set(35,0,0);scene.add(s.target);s.castShadow=true;s.shadow.mapSize.set(3072,3072);Object.assign(s.shadow.camera,{left:-85,right:85,top:70,bottom:-70,far:300});s.shadow.bias=-.0006;scene.add(s);const s2=new THREE.DirectionalLight(0xfff6e6,1.3);s2.position.set(-30,50,90);s2.target.position.set(35,0,0);scene.add(s2.target,s2)}
 if(grp)scene.remove(grp);grp=new THREE.Group();scene.add(grp);const L=D.L[cur];
 const gd=box3(190,.1,110,M(0xcfd4c8),38,-.08,-10);gd.castShadow=false;
 const E=(ps,h,c,y=0)=>(ps||[]).forEach(p=>ext(p,h,M(c),y));
 E(L.green,.14,0x8fb56a);E(L.beds,.45,0x6f9a55);(L.lane||[]).forEach(p=>ext(p,.06,brickM()));E(L.walk,.13,0xe9dabb);E(L.terr,.15,0xd9a583);E(L.hedge,1,0x4f7a43);E(L.bay,.09,0xe8b93c);L.bikes.forEach(p=>{ext(p,.14,M(0xcfc6b4));const x=p[0].map(c=>c[0]),y=p[0].map(c=>c[1]),a=Math.min(...x),b=Math.max(...x),c=Math.min(...y),d=Math.max(...y),v=b-a<d-c,m=M(0x3a4447,{roughness:.4});const n=Math.round(v?d-c:b-a);for(let i=0;i<n;i++){const X=v?(a+b)/2:a+.5+i,Z=v?c+.5+i:(c+d)/2;for(const o of[-.4,.4])box3(.06,.85,.06,m,X+(v?o:0),.55,-(Z+(v?0:o)));box3(v?.86:.06,.06,v?.06:.86,m,X,.97,-Z)}});
 if(L.well)L.well.forEach(p=>{ext(p,.17,M(0xc9c6bd));const c=p[0].map(q=>q[0]),d=p[0].map(q=>q[1]),x0=Math.min(...c)+.11,x1=Math.max(...c)-.11,y1=Math.max(...d)-.11;for(let x=x0;x<x1;x+=.08)box3(.02,.02,y1-Math.min(...d),M(0x1c1e1f),x,.185,-(y1+Math.min(...d))/2)});if(L.ivy)L.ivy.forEach(p=>ext(p,.35,M(0x5f8f4a)));
 if(L.rain){const e=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.1,28),M(0x5f9a8c));e.scale.set(L.rain[2],1,L.rain[3]);e.position.set(L.rain[0],.16,-L.rain[1]);grp.add(e)}
 const cc=[0xf4f4f1,0x3c4247,0x9aa3a8,0x7e2f2b,0x2f4a66,0xd8d4c8];
 (L.apron||[]).forEach(p=>ext(p,.08,M(0xb4c59b)));
 L.stalls.forEach(([k,q],i)=>{ext([q],.08,M(k=='a'?0x5b87b5:0xb4c59b));const n=ext([q],.005,M(0xf6f6f0),.02);n.visible=false;if(k=='a'||i%6==4)return;const [m,a]=carG(q),g=new THREE.Group();g.position.set(m[0],0,-m[1]);g.rotation.y=a;const c=M(cc[i%6],{roughness:.35});box3(4.2,.62,1.72,c,0,.62,0,0,g);box3(2.2,.5,1.5,M(0x2b3338,{roughness:.2}),-.15,1.17,0,0,g);for(const x of[-1.3,1.3])for(const z of[-.8,.8])box3(.6,.6,.18,M(0x1d1f20),x,.33,z,0,g);grp.add(g)});
 {const b=cen(L.bay[0][0]);const g=new THREE.Group();const dd=isD();g.position.set(dd?b[0]:b[0]-1.8,0,-b[1]);if(dd)g.rotation.y=Math.PI/2;box3(5.2,1.9,1.95,M(0xe3b012,{roughness:.4}),0,1.3,0,0,g);box3(.9,.7,1.8,M(0x2b3338),2.2,1.75,0,0,g);for(const x of[-1.7,1.7])for(const z of[-.9,.9])box3(.7,.7,.2,M(0x1d1f20),x,.36,z,0,g);grp.add(g)}
 for(const b of D.nb){const own=/^(2|Mieros)/.test(b[0]);const col=b[0]=='22'||b[0].startsWith('Mieros')?0xdfe8ea:own?0xe0cfa6:b[1]<8?0xa9a49a:b[0]=='11A'?0xc7d5dd:0xece5d8;if(/^2/.test(b[0]))continue;if(own){WP.length=0;ext([b[2]],b[1],M(col));ext([b[2]],.25,M(0x565c60),b[1]);windows(b,b[1],own)}else{const m=ext([b[2]],b[1],M(col,{transparent:true,opacity:.28,depthWrite:false}));m.castShadow=false;const e=new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry,30),new THREE.LineBasicMaterial({color:0x7d8a8c}));grp.add(e)}}
 mick();ivy(L);if(cur=='2F'){const km=M(0xf1efe6);edges(L).forEach(([a,b])=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(l>.02)box3(l+.08,.12,.16,km,(a[0]+b[0])/2,.1,-(a[1]+b[1])/2,Math.atan2(b[1]-a[1],b[0]-a[0]))})}
 for(const b of L.blds)ext(b,2.7,M(0xa05a4c));
 D.neigh.forEach(t=>tree3(t,t[3]?12:7+t[2]*1.3,t[3]?0x3f6148:0x87a873,t[3]));L.kept.forEach(t=>tree3(t,5.5+t[2]*1.4,0x5f9048));L.new.forEach((t,i)=>tree3([t[0],t[1],1.6],5,i%3==1?0xe3b9c6:0x9cc06a));
 if(L.terr.length)for(let i=0;i<4;i++){const x=-18+i*2.8;const u=new THREE.Mesh(new THREE.ConeGeometry(1.15,.5,8),M(i%2?0xf3efe4:0xb4452f));u.position.set(x,2.5,-14.4);u.castShadow=true;grp.add(u);box3(.06,2.4,.06,M(0x555555),x,1.3,-14.4);const tb=new THREE.Mesh(new THREE.CylinderGeometry(.4,.4,.06,14),M(0xffffff));tb.position.set(x,.85,-14.4);grp.add(tb)}
 size3();
}
const draw3=()=>R&&R.render(scene,cam);
function size3(){if(!R)return;const w=$('#stage').clientWidth,h=Math.max(340,Math.min(640,w*.5));R.setSize(w,h,false);$('#c3').style.height=h+'px';cam.aspect=w/h;cam.updateProjectionMatrix();draw3()}
const CAM={over:[[8,62,-88],[35,0,-7]],cafe:[[-29,7,-22],[-8,1,-16]],garden:[[-6.5,12.5,-1.2],[22,0,-9]],n26:[[31.5,4.6,-17.5],[27.2,5.6,0]],street:[[14,7,42],[30,6.5,12]],exit:[[93.5,7,-1.4],[62,.5,-6.5]]};
$('#ivy').onclick=e=>{ivyOn=!ivyOn;e.target.textContent=ivyOn?'Hide ivy':'Show ivy';build3()};
$$('[data-cam]').forEach(b=>b.onclick=()=>{const c=CAM[b.dataset.cam];cam.position.set(...c[0]);ctl.target.set(...c[1]);ctl.update();draw3()});
const txt={
'2F':['Clear the site, marked road','The road comes first: a marked outline of straight lines and single bends, as narrow as a 6 m van allows. Its width is labelled wherever it changes. At no. 28 one car stands further back, so both road edges can turn on the same diagonal, at the same angle as the bend at 24. The two angled cars stand in one line and touch the inner corner of the car parallel to the building. The road edge beside the cars at 22A and 22 continues along the lawn to the exit bend. The walkway runs 0.74 m from the walls, just past the cellar light wells, and turns a square corner at no. 22. One space beside no. 26 gave way to a wider delivery bay. All seven courtyard trees stay.'],
'2E':['Clear the site, straight lines','2D redrawn like a technical drawing. Every kerb is a straight line, and bends have one clear angle with a rounded corner. Four parallel spaces on the northern side start at the left border of no. 26. The spaces in front of 28, 26 and 24 stand in two straight rows, and the parallel cars at 24 are parallel to the opposite kerb. All seven courtyard trees stay.'],
'1A':['Keep the buildings, follow the rules','The parking row stays by the garages, clear of the lawn. The entrance beside i1 stays tight: people and cars share 4.1 m, where the rules ask for 5 m.'],
'1B':['Keep the buildings, maximum cars','A second row of cars goes on both sides of the lane. Four mature courtyard trees go, and the large tree on the 11A boundary loses root space.'],
'1C':['Keep the buildings, diagonal one-way','Diagonal bays east of the garages and parallel bays along the fence, on reinforced green surfaces. All seven courtyard trees stay. Entrance beside i1 stays tight.'],
'2C':['Clear the site, diagonal one-way','My first choice, if the authority accepts cars beside the fence. Diagonal bays face the garden, parallel bays line the fence, and all seven courtyard trees stay. The café terrace and separate walkway are as in 2A.'],
'2D':['Clear the site, parking in three bands','Your previous brief. Perpendicular rows face nos. 28 and 26, five parallel spaces line the northern side, and the delivery bay sits on the axis of no. 26, with the path to its door behind it. Plot borders are drawn but no longer steer the layout. At 24 three parallel cars follow one curve along the lane. A path links the door of 22A to the lane. All seven courtyard trees stay. At 22A and 22 the lane follows the northern boundary, with three parallel cars beside it and lawn wedges toward the houses.'],
'2A':['Clear the site, follow the rules','The safe choice for a permit. A café terrace and a separate walkway replace i1 and its garage. All seven courtyard trees stay.'],
'2B':['Clear the site, maximum cars','The most spaces, but six of seven courtyard trees go and cars stand close to ground-floor windows.']};
function row(ok,a,b){return `<tr><td>${a}</td><td>${b}</td><td class="${ok===true?'ok':ok===false?'no':'q'}">${ok===true?'Meets':ok===false?'Does not meet':'To confirm'}</td></tr>`}
function info(){const r=D.L[cur].r,f=(x,n=1)=>x.toFixed(n);
 $('#h').textContent=cur+'. '+txt[cur][0];$('#d').textContent=txt[cur][1];
 $('#n').innerHTML=[[r.cars+(r.garages?` + ${r.garages}`:''),r.garages?'spaces + garages':'parking spaces'],[Math.round(r.green)+' m²',`planted ground, ${Math.round(r.green/D.area*100)}% of site`],[`${r.kept} of 7`,'mature trees kept'],[r.new,'new trees']].map(x=>`<div><b>${x[0]}</b><span>${x[1]}</span></div>`).join('');
 $('#chk').innerHTML=row(r.win>=(r.groups[0]>10?10:7),'Cars to residential windows: 7 m, or 10 m for groups over 10',f(r.win)+' m')+row(r.bou>=(r.groups[0]>10?6:3),'Cars to the site boundary: 3 m, or 6 m for groups over 10',f(r.bou)+' m')+row(r.bayWin>=10&&r.bayBou>=6,'Van bay: 10 m to windows, 6 m to the boundary',`${f(r.bayWin)} m; ${f(r.bayBou)} m`)+(cur[1]=='C'?row(true,'Aisle beside 60° bays: 4.0 m','4.0 m'):row(true,'Aisle beside perpendicular spaces: 5.0 m',cur[1]=='E'?'5.0 to 5.3 m':'5.0 m'))+row(cur[0]=='2'?true:false,'Entrance: 3 m lane plus separate path, or 5 m shared surface',cur=='2F'?'3.8 m lane + 1.2 m path':isD()?'3.4 m lane + 1.2 m path':cur[0]=='2'?'3.4 m lane + 2.0 m path':'4.1 m shared')+row(true,'Path: 1.8 m, or 1.2 m with passing places every 25 m',isD()?'1.2 m, passing places at most 20 m apart':`${f(r.walkIn)} m; ${f(r.walk)} m by the steps at no. 22`)+row(true,'Both entrances and the link between them stay','Kept')+row(null,'20% greenery across the whole MW 21 unit (about 805 m²)',`${Math.round(r.green)} m² here, plus ${Math.round(r.grassed)} m² grass-jointed`);
}
function go(){plan();info();$$('[data-l]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l==cur));$$('[data-v]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==view));$('#p2').hidden=view!='2d';$('#p3').hidden=view!='3d';$('#p4').hidden=view!='ph';$('#aer').hidden=$('.leg').hidden=view!='2d';if(view=='ph')shotTo(shot);if(view=='3d'){try{build3()}catch(e){console.error(e);$('#e3').hidden=false}}}
$$('[data-l]').forEach(b=>b.onclick=()=>{cur=b.dataset.l;if(view=='ph'&&cur!='2F')view='2d';go()});$$('[data-v]').forEach(b=>b.onclick=()=>{view=b.dataset.v;if(view=='ph')cur='2F';go()});
$('#ph').onchange=e=>{photo=e.target.checked;plan()};addEventListener('resize',size3);
const ks=['1A','1B','1C','2A','2B','2C','2D','2E','2F'],c=(l,f)=>`<tr><th scope="row">${l}</th>${ks.map(k=>`<td class="${k=='2F'?'rec':''}">${f(D.L[k].r)}</td>`).join('')}</tr>`;
$('#cmp').innerHTML=c('Open parking spaces',r=>r.cars)+c('Garages kept',r=>r.garages||'–')+`<tr><th scope="row">Delivery and taxi bay</th>${ks.map(k=>`<td class="${k=='2F'?'rec':''}">${k=='2F'?'6.1 × 7.2 m':k[1]>'C'?'3.6 × 7.2 m':'10 × 3 m'}</td>`).join('')}</tr>`+c('Planting strip at the walls',r=>r.ivyL?'About '+Math.round(r.ivyL)+' m':'Not drawn')+c('Planted ground',r=>`${Math.round(r.green)} m² (${Math.round(r.green/D.area*100)}%)`)+c('Change from today (about 520 m²)',r=>(r.green>D.today.green?'+':'−')+Math.abs(Math.round((r.green-D.today.green)/10)*10)+' m²')+c('Grass-jointed parking, extra',r=>Math.round(r.grassed)+' m²')+c('Mature courtyard trees kept',r=>r.kept+' of 7')+c('Café terrace',r=>r.terr?Math.round(r.terr)+' m²':'–')+c('Lane on plot 135 (no. 17)',r=>r.off>1?Math.round(r.off)+' m²':'None')+c('Parking distances',r=>r.win>=7&&r.bou>=3?'Met':'Not met')+c('Entrance width',r=>r.terr?'Met':'Not met');
// photoreal stills and the linked 360 degree walk (Blender Cycles)
let shot='pano',PR,ps,pc,yaw=-.75,pit=-.06,fov=70,at='r06',ball,marks=[],hot=null,busy=0;
const W=window.WALK,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,lim=v=>Math.max(-1.45,Math.min(1.45,v));
const drawP=()=>{if(!PR||view!='ph'||shot!='pano')return;const el=$('#shot'),w=el.clientWidth,h=el.clientHeight;PR.setSize(w,h,false);pc.aspect=w/h;pc.fov=fov;pc.updateProjectionMatrix();const c=Math.cos(pit);pc.lookAt(Math.sin(yaw)*c,Math.sin(pit),-Math.cos(yaw)*c);marks.forEach(m=>m.children.forEach(o=>{if(o.material.color)o.material.color.set(m.userData.id==hot?0xf4c542:0xffffff)}));PR.render(ps,pc);const [s,d]=W[at];$('#cone').setAttribute('transform',`translate(${s} ${-d}) rotate(${180+yaw*180/Math.PI})`)};
const texs=new Map();
function tex(id){if(!texs.has(id))texs.set(id,new Promise((ok,no)=>{const i=new Image();i.onload=()=>{const mx=PR.capabilities.maxTextureSize;let src=i;if(i.width>mx){src=document.createElement('canvas');src.width=mx;src.height=mx/2;src.getContext('2d').drawImage(i,0,0,mx,mx/2)}const t=new THREE.Texture(src);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;ok(t)};i.onerror=()=>{texs.delete(id);no(Error('view '+id+' did not load'))};i.src='data:image/webp;base64,'+$('#w_'+id).textContent.trim()}));return texs.get(id)}
const near=id=>W[id][4].map(k=>{const a=W[id],b=W[k];return{id:k,x:a[0]-b[0],y:b[2]-a[2],z:b[1]-a[1],up:b[2]-a[2]>5||(a[2]>10&&b[2]>10)}});
function marksFor(id){marks.forEach(m=>ps.remove(m));marks=near(id).map(n=>{const g=new THREE.Group(),l=Math.hypot(n.x,n.z),mt=o=>new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,depthTest:false,side:THREE.DoubleSide,...o});g.userData=n;
 const add=(geo,o,r)=>{const m=new THREE.Mesh(geo,mt(o));m.renderOrder=r;g.add(m)};const y=n.up?n.y:-W[id][2]+.03;add(new THREE.RingGeometry(.40,.55,48),{opacity:.95},5);add(new THREE.CircleGeometry(.40,48),{opacity:.28},4);
 g.position.set(n.x,y,n.z);const k=Math.hypot(l,y);g.scale.setScalar(Math.max(1,k/9)*(n.up?.8:1));if(n.up)g.lookAt(0,0,0);else g.rotation.x=-Math.PI/2;ps.add(g);return g})}
const say=()=>{$('#cap').textContent=W[at][3]+'. Drag to look around and click a white ring to move there.';$('#goto').value=at;$$('#map .pt').forEach(p=>p.classList.toggle('on',p.dataset.p==at))};
async function goTo(id){if(busy)return;busy=1;$('#shot').classList.add('load');try{const t=await tex(id),m=new THREE.Mesh(ball.g,new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:0,depthTest:false}));m.rotation.y=-Math.PI/2;m.renderOrder=2;const old=ball.m;marks.forEach(x=>ps.remove(x));marks=[];hot=null;at=id;ps.add(m);say();
 if(old&&!calm)await new Promise(ok=>{const t0=performance.now(),f=()=>{const k=Math.min(1,(performance.now()-t0)/380);m.material.opacity=k;drawP();k<1?requestAnimationFrame(f):ok()};f()});
 m.material.opacity=1;m.renderOrder=1;if(old){ps.remove(old);old.material.dispose()}ball.m=m;marksFor(id);const keep=new Set([id,...W[id][4]]);for(const[k,p]of texs)if(!keep.has(k)){texs.delete(k);p.then(t=>t.dispose(),()=>0)}drawP();setTimeout(()=>W[id][4].filter(k=>k[0]==id[0]).slice(0,2).forEach(k=>at==id&&tex(k).catch(()=>0)),250)}
 catch(e){console.error(e);$('#cap').textContent='This view could not be loaded. Pick another point on the map.'}finally{busy=0;$('#shot').classList.remove('load')}}
function pick(e){const r=$('#c4').getBoundingClientRect();let best=null,bd=44;const v=new THREE.Vector3();marks.forEach(m=>{v.copy(m.position).project(pc);if(v.z>1)return;const x=(v.x+1)/2*r.width,y=(1-v.y)/2*r.height,d=Math.hypot(x-(e.clientX-r.left),(y-(e.clientY-r.top))*1.4);if(d<bd){bd=d;best=m.userData}});return best}
function step(back){const w=yaw+(back?Math.PI:0);let b=null,bd=1.05;near(at).forEach(n=>{let a=Math.atan2(n.x,-n.z)-w;a=Math.abs(Math.atan2(Math.sin(a),Math.cos(a)));if(a<bd){bd=a;b=n}});if(b)goTo(b.id)}
function pano(){if(PR){say();return drawP()}const el=$('#c4');PR=new THREE.WebGLRenderer({canvas:el,antialias:true,preserveDrawingBuffer:true});PR.setPixelRatio(Math.min(2,devicePixelRatio));ps=new THREE.Scene();pc=new THREE.PerspectiveCamera(fov,16/9,.1,200);const g=new THREE.SphereGeometry(100,96,48);g.scale(-1,1,1);ball={g,m:null};goTo(at);
 let d=null;const pts=new Map();let pin=0;const gap=()=>{const[a,b]=[...pts.values()];return Math.hypot(a[0]-b[0],a[1]-b[1])};
 el.onpointerdown=e=>{pts.set(e.pointerId,[e.clientX,e.clientY]);el.setPointerCapture(e.pointerId);if(pts.size==2){pin=gap();d=null}else d=[e.clientX,e.clientY,yaw,pit,0]};
 el.onpointermove=e=>{if(pts.has(e.pointerId))pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size==2){const n=gap();fov=Math.max(30,Math.min(95,fov*pin/n));pin=n;return drawP()}if(!d){const p=pick(e),h=p?p.id:null;el.style.cursor=h?'pointer':'grab';el.title=h?W[h][3]:'';if(h!=hot){hot=h;drawP()}return}
  if(Math.hypot(e.clientX-d[0],e.clientY-d[1])>5)d[4]=1;const k=fov/el.clientHeight*Math.PI/180;yaw=d[2]-(e.clientX-d[0])*k;pit=lim(d[3]+(e.clientY-d[1])*k);drawP()};
 el.onpointerup=e=>{pts.delete(e.pointerId);if(d&&!d[4]){const p=pick(e);if(p)goTo(p.id)}d=null};el.onpointercancel=e=>{pts.delete(e.pointerId);d=null};
 el.onkeydown=e=>{const t={ArrowLeft:()=>yaw-=.15,ArrowRight:()=>yaw+=.15,ArrowUp:()=>e.shiftKey?pit=lim(pit+.1):step(0),ArrowDown:()=>e.shiftKey?pit=lim(pit-.1):step(1),'+':()=>fov=Math.max(30,fov-5),'-':()=>fov=Math.min(95,fov+5)}[e.key];if(t){e.preventDefault();t();drawP()}};
 el.addEventListener('wheel',e=>{e.preventDefault();fov=Math.max(30,Math.min(95,fov+Math.sign(e.deltaY)*4));drawP()},{passive:false})}
$('#map').innerHTML=`<image href="${window.SHOT.map}" x="-28" y="-25" width="131" height="46"/><g id="cone"><path d="M0 0L-6 -11A12.5 12.5 0 0 1 6 -11Z"/></g>`+Object.entries(W).map(([k,p])=>`<g class="pt${k[0]=='a'?' air':''}" data-p="${k}"><circle class="hit" cx="${p[0]}" cy="${-p[1]}" r="2.6"/><circle cx="${p[0]}" cy="${-p[1]}" r="1.15"/><title>${p[3]}</title></g>`).join('');
$$('#map .pt').forEach(p=>p.onclick=()=>goTo(p.dataset.p));
$('#goto').innerHTML=[['r','Road'],['w','Walkway'],['c','Café, bay and garden','cbg'],['a','From the air']].map(([k,l,m])=>`<optgroup label="${l}">${Object.keys(W).filter(i=>(m||k).includes(i[0])).map(i=>`<option value="${i}">${W[i][3]}</option>`).join('')}</optgroup>`).join('');$('#goto').onchange=e=>goTo(e.target.value);
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('#shot').requestFullscreen().catch(e=>console.warn(e));document.addEventListener('fullscreenchange',()=>{$('#full').textContent=document.fullscreenElement?'Leave full screen':'Full screen';drawP()});if(!document.fullscreenEnabled)$('#full').hidden=true;
function shotTo(k){shot=k;const p=k=='pano',b=$(`[data-s=${k}]`);$('#shot').classList.toggle('walk',p);$('#im').hidden=p;$('#c4').hidden=!p;$('#mapbox').hidden=$('#wbar').hidden=!p;$('#cap').textContent=b.dataset.c;if(p){try{pano()}catch(e){console.error(e);$('#cap').textContent='This browser cannot show the 360° walk. The still pictures below show the same places.'}}else{$('#im').src=window.SHOT[k];$('#im').alt=b.dataset.c}$$('[data-s]').forEach(x=>x.setAttribute('aria-pressed',x==b))}
$$('[data-s]').forEach(b=>{b.querySelector('img').src=window.SHOT['t_'+b.dataset.s];b.onclick=()=>shotTo(b.dataset.s)});addEventListener('resize',drawP);
window.__walk={goTo,st:()=>({at,yaw,pit,fov,busy,marks:marks.map(m=>{const v=m.position.clone().project(pc);return[m.userData.id,+((v.x+1)/2).toFixed(3),+((1-v.y)/2).toFixed(3),v.z<1]})}),look:(y,p,f)=>{yaw=y;pit=p;if(f)fov=f;drawP()}};
window.__go=(l,v)=>{cur=l;view=v;go()};go();
