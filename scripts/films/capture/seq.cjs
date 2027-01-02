// Records a page frame by frame on a clock we turn by hand: nothing depends on how fast this Mac is.
const {chromium}=require(process.env.PW),fs=require('fs'),path=require('path');const FPS=60;
exports.seq=async(name,{url,w,h,d=3,init,arg,patch,pre=0,len,fixed},setup,acts)=>{const dir='seq/'+name;fs.mkdirSync(dir,{recursive:true});
 const b=await chromium.launch({channel:'chrome'}),p=await(await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:d,locale:'cs-CZ',colorScheme:'dark'})).newPage();p.on('pageerror',e=>console.log(name,e.message.slice(0,200)));
 if(init)await p.addInitScript(init,arg);if(patch)await p.route(u=>u.href.startsWith(url.split('?')[0]),async r=>{const x=await r.fetch();await r.fulfill({response:x,body:patch(await x.text())})});
 await p.clock.install({time:new Date('2027-01-02T09:41:00')});if(fixed)await p.clock.pauseAt(new Date("2027-01-02T09:41:01"));await p.goto(url);await setup(p);if(!fixed)await p.clock.pauseAt(await p.evaluate(()=>Date.now()+400));await p.clock.runFor(pre);
 const C=await p.context().newCDPSession(p);await C.send('Emulation.setDefaultBackgroundColorOverride',{color:{r:0,g:0,b:0,a:0}});
 const step=dt=>p.evaluate(dt=>{const M=window.__anim||(window.__anim=new Map());window.__vt=(window.__vt||0)+dt;for(const a of document.getAnimations()){if(M.get(a)==="done")continue;if(!M.has(a)){M.set(a,window.__vt-dt);a.pause()}const e=a.effect.getComputedTiming().endTime,t=window.__vt-M.get(a);if(t>=e){a.finish();M.set(a,"done")}else a.currentTime=t}},dt);
 const[A,Z]=(process.env.PART||"0/1").split("/").map(Number);const q=[...acts].sort((a,b)=>a[0]-b[0]);let last=0;const N=Math.round(len*FPS);for(let i=0;i<N;i++){while(q.length&&q[0][0]<=i/FPS+1e-6)await q.shift()[1](p);const now=Math.round((i+1)*1000/FPS);await p.clock.runFor(now-last);await step(now-last);last=now;
  if(i<Math.floor(N*A/Z)||i>=Math.floor(N*(A+1)/Z))continue;const{data}=await C.send('Page.captureScreenshot',{format:'png',optimizeForSpeed:true});fs.writeFileSync(`${dir}/${String(i).padStart(4,'0')}.png`,Buffer.from(data,'base64'))}
 console.log(name,N);await b.close()};
