const {chromium}=require(process.env.PW),fs=require('fs'),path=require('path');
const now=Date.now(),ago=d=>new Date(now-d*864e5).toISOString();
const S=(id,title,company,location,min,max,fit,fitSummary,remote=false)=>({id,title,company,location,remote,salaryMin:min,salaryMax:max,query:'Jobs.cz',fitScore:fit,fitSummary,coverLetter:null,jobUrl:'https://example.com/'+id,foundAt:ago(.1)});
const sug=[S('s1','Junior vývojář, TypeScript a AI','Modrá linka s.r.o.','Hradec Králové',38000,48000,91,'React a TypeScript sedí, agenty už stavíš. Chybí rok praxe ve firmě.'),
S('s2','Správce interních aplikací','Labská data a.s.','Pardubice',35000,45000,78,'SQL a podpora uživatelů sedí. Chtějí i základy sítí.'),
S('s3','Junior automatizace procesů','Kovárna Software','Hradec Králové',36000,44000,74,'Skripty a API sedí. Power Automate se dá doučit.',true),
S('s4','Tester webových aplikací','Šestka Systems','Pardubice',32000,40000,63,'Playwright znáš, firma chce i ruční testy na směny.'),
S('s5','Technik podpory','Novák & syn IT','Hradec Králové',30000,38000,52,'Podpora sedí, vývoj skoro žádný.')];
const A=(id,stage,role,company,location,min,max,fit,days,iv=null)=>({id,company,role,jobUrl:'https://example.com/'+id,location,salaryMin:min,salaryMax:max,source:'Jobs.cz (scout)',notes:null,fitScore:fit,fitSummary:null,interviewAt:iv,stage,appliedDate:null,lastActivityAt:ago(days),createdAt:ago(days+3),updatedAt:ago(days)});
let apps=[A('w2','wishlist','Vývojář interních nástrojů','Dřevostavby Orel','Pardubice',35000,45000,72,1),
A('a1','applied','Junior full-stack vývojář','Polabí Digital','Pardubice',36000,46000,84,2),A('a2','applied','IT specialista','Mlýny Hradec','Hradec Králové',34000,42000,69,5),
A('i1','interview','Junior AI vývojář','Ateliér Kódu','Hradec Králové',40000,50000,88,0,new Date(now+3*864e5).toISOString().slice(0,10)),
A('r1','rejected','PHP programátor','Starý web s.r.o.','Praha',null,null,null,20),A('r2','rejected','Správce sítě','Kabel Plus','Chrudim',null,null,null,24),A('n1','no_reply','Helpdesk','Tichá pošta a.s.','Pardubice',null,null,null,32)];
const brief={status:'ready',error:null,createdAt:ago(.1),brief:{company:'Ateliér Kódu dělá weby a interní nástroje pro menší výrobní firmy. Tým má dvanáct lidí a AI teď zavádí do podpory zákazníků.',role:'Stavba menších AI funkcí do hotových aplikací, hlavně v TypeScriptu.',
questions:[{question:'Jak poznáte, že AI odpověděla špatně?',answer:'Ukaž Job Tracker: levnější model třídí, přísnější přeměří výsledek a rozhoduješ ty.'},{question:'Co byste udělal, když limit modelu dojde?',answer:'Popiš přepnutí na záložní model a frontu, která počká do dalšího dne.'},{question:'Proč chcete pracovat zrovna u nás?',answer:'Navaž na jejich nástroje pro výrobu. Sám sis postavil aplikaci místo tabulky.'}],
gaps:[{gap:'Praxe v týmu.',handle:'Řekni to rovnou a ukaž pull requesty a testy.'}],topics:['Workers a D1','Testy v Playwrightu'],ask:['Kdo bude číst můj kód?','Jak vypadá první měsíc?'],sources:['https://example.com/']}};
(async()=>{const b=await chromium.launch({channel:'chrome'});const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:3,colorScheme:'dark',locale:'cs-CZ'});
await p.addInitScript(()=>localStorage.setItem('job-tracker.admin-key','demo'));
await p.route('**/*',async r=>{const u=new URL(r.request().url()),m=r.request().method();if(u.hostname!=='film.test')return r.abort();
 const j=x=>r.fulfill({json:x});const q=u.pathname;
 if(q=='/api/applications')return j(apps);if(q=='/api/suggestions')return j({suggestions:sug,queued:0});if(q=='/api/followups')return j([]);
 if(q.endsWith('/accept')){const a=A('w1','wishlist',sug[0].title,sug[0].company,sug[0].location,38000,48000,91,0);apps=[a,...apps];return j(a)}
 if(q.endsWith('/brief'))return j(brief);if(m=='PATCH'){const id=q.split('/').pop();return j({...apps.find(a=>a.id==id),...r.request().postDataJSON()})}
 if(q.startsWith('/api'))return r.fulfill({status:404,json:{error:'x'}});
 const f=path.join('app',q=='/'?'index.html':q);return r.fulfill({path:f})});
const out={};const box=async l=>{const x=await l.boundingBox();return [x.x,x.y+await p.evaluate(()=>scrollY),x.width,x.height]};
const shot=async n=>{await p.waitForTimeout(250);await p.screenshot({path:n+'.png',fullPage:true});};
await p.goto('http://film.test/');await p.getByRole('button',{name:'Inbox'}).click();await p.getByText('Modrá linka').first().waitFor();await p.evaluate(()=>document.fonts.ready);
out.card=await box(p.locator('li').first());const add=p.getByRole('button',{name:'Add to Wishlist'}).first();out.add=await box(add);await shot('inbox');await add.hover();await shot('inbox_h');await add.click();await p.mouse.move(5,700);await shot('inbox2');
const bt=p.getByRole('button',{name:'Board'});out.board=await box(bt);await bt.click();await p.getByText('Ateliér Kódu',{exact:true}).waitFor();await p.mouse.move(5,700);await shot('board');
const c=p.locator('li').filter({hasText:'Modrá linka'}),col=p.locator('section').filter({has:p.getByRole('heading',{name:'Applied',exact:true})});out.w1=await box(c);out.col=await box(col);
const dt=await p.evaluateHandle(()=>new DataTransfer());await c.dispatchEvent('dragstart',{dataTransfer:dt});await col.dispatchEvent('dragover',{dataTransfer:dt});await shot('over');await col.dispatchEvent('drop',{dataTransfer:dt});await shot('dropped');out.w1b=await box(c);
const pr=p.getByRole('button',{name:'Prep'});out.prep=await box(pr);out.i1=await box(p.locator('li').filter({hasText:'Ateliér Kódu'}));await pr.hover();await shot('prep_h');await pr.click();await p.getByText('Jak poznáte').waitFor();
await p.setViewportSize({width:1280,height:1150});await shot('prep');out.q=await box(p.locator('ol'));
fs.writeFileSync('boxes.json',JSON.stringify(out));console.log(JSON.stringify(out));await b.close()})()
