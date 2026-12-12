// shared Playwright helpers: local three.js, block other hosts, collect errors
const path=require('path');const D=path.join(__dirname,'../deps/node_modules/three');
async function prep(p,opt={}){const err=[];p.on('pageerror',e=>err.push('PAGEERR '+e.message));p.on('console',m=>{if(m.type()==='error'&&!/ERR_|404|Failed to load resource/.test(m.text()))err.push('CONSOLE '+m.text().slice(0,160))});
 await p.addInitScript(o=>{if(o.all)window.__m45all=1;if(o.hq)window.__FH_HQ=1;const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,c){if(c){delete c.failIfMajorPerformanceCaveat;c.preserveDrawingBuffer=true}return g.call(this,t,c)}},opt);
 await p.route('**/*',r=>{const u=r.request().url();
  if(u.includes('three.min.js'))return r.fulfill({path:D+'/build/three.min.js',contentType:'text/javascript'});
  const m=u.match(/three@0\.128\.0\/examples\/js\/(.*)$/);if(m)return r.fulfill({path:D+'/examples/js/'+m[1],contentType:'text/javascript'});
  if(u.startsWith('http://localhost:8771/'))return r.continue();return r.abort()});
 return err}
module.exports={prep,BASE:'http://localhost:8771/index.html'};
