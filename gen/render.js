// node gen/render.js <hash> <key> [hmOnly]  -> out/stills3|stillsE|stillsN/<key>-<view>*.png + out/stills3/tags-<key>.json
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {prep,BASE}=require('./lib');
const [hash,key,hmOnly]=process.argv.slice(2);const O=path.join(__dirname,'../out');['stills3','stillsE','stillsN'].forEach(d=>fs.mkdirSync(O+'/'+d,{recursive:true}));
const V=['iso','front','ramp','under','top','street'];
const save=(f,u)=>fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:1.2});await p.emulateMedia({reducedMotion:'reduce'});
 const err=await prep(p,{hq:1});
 await p.goto(BASE+hash);await p.waitForTimeout(2500);
 await p.click('#go3d');await p.waitForTimeout(7000);
 const size=await p.evaluate(()=>{const c=__fh3d.renderer.domElement;return [c.width,c.height]});console.log('canvas',size);
 const tags={};
 const click=async id=>{await p.evaluate(id=>document.getElementById(id).click(),id)};
 const grab=()=>p.evaluate(()=>__fh3d.renderer.domElement.toDataURL('image/png'));
 const tagPos=()=>p.evaluate(()=>{const f=__fh3d,T=THREE,v=new T.Vector3();f.camera.updateMatrixWorld();return f.LABELS.map(l=>{v.copy(l.v).project(f.camera);const vis=v.z<1&&Math.abs(v.x)<1.05&&Math.abs(v.y)<1.05;return vis?[+((v.x+1)/2).toFixed(4),+((1-v.y)/2).toFixed(4)]:null})});
 const hm=()=>p.evaluate(()=>{const f=__fh3d,T=THREE,r=f.renderer,sc=f.scene;
   const hidden=[];sc.traverse(o=>{if(o.isMesh&&o.material&&o.material.type==='ShaderMaterial'&&o.geometry&&o.geometry.boundingSphere===null)o.geometry.computeBoundingSphere();
     if(o.isMesh&&o.material&&o.material.type==='ShaderMaterial'&&o.geometry.boundingSphere&&o.geometry.boundingSphere.radius>150&&o.visible){o.visible=false;hidden.push(o)}});
   const keep={bg:sc.background,fog:sc.fog,tm:r.toneMapping,enc:r.outputEncoding,ov:sc.overrideMaterial,cc:r.getClearColor(new T.Color()),ca:r.getClearAlpha()};
   const m=new T.ShaderMaterial({vertexShader:'varying float hY;void main(){vec4 w=modelMatrix*vec4(position,1.0);hY=w.y;gl_Position=projectionMatrix*viewMatrix*w;}',
     fragmentShader:'varying float hY;void main(){float v=clamp(floor((hY+0.2)/0.05+0.5),0.0,254.0)/255.0;gl_FragColor=vec4(v,v,v,1.0);}',side:T.DoubleSide});
   sc.background=new T.Color(1,1,1);sc.fog=null;r.toneMapping=T.NoToneMapping;r.outputEncoding=T.LinearEncoding;sc.overrideMaterial=m;r.setClearColor(0xffffff,1);
   const rt=r.getRenderTarget(),ac=r.autoClear;r.setRenderTarget(null);r.autoClear=true;r.clear();r.render(sc,f.camera);const u=r.domElement.toDataURL('image/png');r.setRenderTarget(rt);r.autoClear=ac;
   sc.background=keep.bg;sc.fog=keep.fog;r.toneMapping=keep.tm;r.outputEncoding=keep.enc;sc.overrideMaterial=keep.ov;r.setClearColor(keep.cc,keep.ca);hidden.forEach(o=>o.visible=true);m.dispose();
   sc.traverse(o=>{if(o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(x=>x.needsUpdate=true)});return u});
 for(const v of V){
  await click('v-'+v);await click('dn-day');await p.waitForTimeout(2500);
  tags[key+'-'+v]=await tagPos();
  if(!hmOnly){save(`${O}/stills3/${key}-${v}.png`,await grab())}
  save(`${O}/stills3/${key}-${v}-hm.png`,await hm());await p.waitForTimeout(400);
  if(hmOnly)continue;
  await click('dn-eve');await p.waitForTimeout(2500);save(`${O}/stillsE/${key}-${v}-eve.png`,await grab());
  await click('dn-night');await p.waitForTimeout(2500);save(`${O}/stillsN/${key}-${v}-non.png`,await grab());
  await click('lz-all');await p.waitForTimeout(2500);save(`${O}/stillsN/${key}-${v}-noff.png`,await grab());
  await click('lz-all');await click('dn-day');await p.waitForTimeout(500);
  console.log('done',key,v)}
 fs.writeFileSync(`${O}/stills3/tags-${key}.json`,JSON.stringify(tags));
 console.log('errors',err);await b.close()})();
