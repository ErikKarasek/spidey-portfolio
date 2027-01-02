// Drives a real build of an app in headless Chrome and keeps what it shows: screens, and where things were on them.
const {chromium}=require(process.env.PW),fs=require('fs'),path=require('path');
exports.now=Date.now();exports.ago=d=>new Date(exports.now-d*864e5).toISOString();exports.day=d=>new Date(exports.now+d*864e5).toISOString().slice(0,10);
exports.film=async(name,o,go)=>{const dir=path.join('shots',name);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
 const b=await chromium.launch({channel:'chrome'}),c=await b.newContext({viewport:{width:o.w||1280,height:o.h||720},deviceScaleFactor:o.d||3,colorScheme:o.scheme||'dark',locale:o.locale||'cs-CZ',isMobile:!!o.mobile,hasTouch:!!o.mobile});
 const p=await c.newPage();p.on('pageerror',e=>console.log(name,'pageerror',e.message.slice(0,160)));if(o.init)await p.addInitScript(o.init,o.arg);
 if(o.dir)await p.route('**/*',async r=>{const u=new URL(r.request().url());if(u.hostname!=='film.test')return (o.allow&&o.allow.test(u.hostname))?r.continue():r.abort();
  const a=o.api&&await o.api(u,r.request());if(a!==undefined&&a!==null&&a!==false)return r.fulfill(a.raw||{json:a});
  let f=path.join(o.dir,decodeURIComponent(u.pathname));if(u.pathname.endsWith('/'))f+='index.html';return fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:'{}'})});
 const boxes={},k={p,boxes,box:async(id,l)=>{const x=await(typeof l=='string'?p.locator(l).first():l).boundingBox();boxes[id]=[x.x,x.y+await p.evaluate(()=>scrollY),x.width,x.height];return boxes[id]},
  shot:async(n,full=true,wait=250)=>{await p.waitForTimeout(wait);await p.screenshot({path:path.join(dir,n+'.png'),fullPage:full})}};
 try{await p.goto(o.url||'http://film.test/',{timeout:60000});await p.evaluate(()=>document.fonts.ready);await go(k)}catch(e){console.log(name,'FAIL',e.message.slice(0,400));await p.screenshot({path:path.join(dir,'fail.png')}).catch(()=>{})}
 fs.writeFileSync(path.join(dir,'boxes.json'),JSON.stringify({w:o.w||1280,d:o.d||3,boxes}));console.log(name,JSON.stringify(boxes));await b.close()};
