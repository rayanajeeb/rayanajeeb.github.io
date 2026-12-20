import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';
import fs from 'node:fs/promises';
import path from 'node:path';

const base = process.env.PREVIEW_BASE || 'http://127.0.0.1:8765';
const slugs = ['', 'research', 'portfolio', 'software', 'publications', 'experience', 'education', 'cv', 'contact'];
const sizes = { desktop:[1440,900], laptop:[1280,800], tablet:[768,1024], mobile:[390,844], small:[320,640] };
const errors = [], warnings = [], checks = [], visual = [];
const report = (name, ok, detail='') => { checks.push({name,ok,detail}); if(!ok) errors.push(name+(detail?' — '+detail:'')); };
await fs.mkdir('screenshots',{recursive:true}); await fs.mkdir('reports',{recursive:true});
const browser = await chromium.launch({headless:true, args:['--no-sandbox']});
for(const [size,[width,height]] of Object.entries(sizes)){
  const context = await browser.newContext({viewport:{width,height}, deviceScaleFactor:1, reducedMotion:'reduce'});
  const page = await context.newPage();
  const pageErrors=[];
  page.on('pageerror', e => pageErrors.push(String(e)));
  page.on('response', r=>{if(r.url().startsWith(base) && r.status() >= 400)pageErrors.push(r.url()+' HTTP '+r.status());});
  for(const slug of slugs){
    const url = base+'/'+(slug?slug+'/':'');
    const name = slug||'home';
    try{
      const response=await page.goto(url,{waitUntil:'networkidle',timeout:30000});
      report(name+' '+size+' http', !!response && response.ok(),String(response?.status()));
      await page.screenshot({path:path.join('screenshots',name+'-'+size+'.png'),fullPage:true, animations:'disabled'});
      const state=await page.evaluate(()=>{
        const n=document.querySelector('nav');
        let jsonOK=true;try{for(const t of document.querySelectorAll('script[type="application/ld+json"]'))JSON.parse(t.textContent)}catch{jsonOK=false}
        const meta = document.querySelector('meta[name=description]')?.content;
        const canonical = document.querySelector('link[rel=canonical]')?.href;
        const og=document.querySelector('meta[property="og:title"]')?.content;
        const badImg=[...document.images].filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.src);
        const b=document.body.getBoundingClientRect();
        return {overflow:document.documentElement.scrollWidth-innerWidth,bodyOverflow:b.right-innerWidth,hasMain:!!document.querySelector('main'),navCount:n?.querySelectorAll('a[href]').length,headings:document.querySelectorAll('h1').length,desc:!!meta,canonical,og:!!og,jsonOK,badImg,js:!!document.querySelector('#primary-links'),title:document.title};
      });
      report(name+' '+size+' horizontal overflow',state.overflow<=1,String(state.overflow));
      report(name+' '+size+' images',state.badImg.length===0,state.badImg.join(','));
      report(name+' '+size+' landmarks',state.hasMain && state.headings===1 && state.navCount>=9,JSON.stringify({headings:state.headings,nav:state.navCount}));
      report(name+' '+size+' metadata',state.desc&&state.og&&state.jsonOK&&state.canonical==='https://rayanajeeb.github.io/'+(slug?slug+'/':''),'canonical '+state.canonical);
      if(size==='desktop'||size==='mobile'){
        const results=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
        visual.push({name,size,accessibilityViolations:results.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target)}))});
        report(name+' '+size+' axe WCAG',results.violations.length===0,results.violations.map(v=>v.id).join(', '));
      }
    }catch(e){report(name+' '+size+' browser',false,String(e));}
  }
  report(size+' browser JavaScript errors',pageErrors.length===0,pageErrors.join(' | '));
  if(size==='mobile'||size==='small'){
    await page.goto(base+'/',{waitUntil:'domcontentloaded'});
    const toggle=page.locator('[data-menu-toggle]');
    report(size+' mobile navigation present',await toggle.isVisible());
    await toggle.click();
    report(size+' mobile menu opens',await toggle.getAttribute('aria-expanded')==='true');
    await page.locator('#primary-links a[href="/software/"]').click();
    report(size+' mobile link transition',new URL(page.url()).pathname==='/software/');
  }
  await context.close();
}
const request=await browser.newContext();
try{
 const response=await request.request.get(base+'/CV_Rayan_Ajeeb.pdf');
 const body=await response.body();
 report('CV PDF resource',response.ok()&&body.subarray(0,4).toString()==='%PDF',response.status()+' '+body.length+' bytes');
}catch(e){report('CV PDF resource',false,String(e));}
try{
 const response=await request.request.get(base+'/profile.jpg');
 const body=await response.body();
 report('Existing portrait resource',response.ok()&&body.length>1000,response.status()+' '+body.length+' bytes');
}catch(e){report('Existing portrait resource',false,String(e));}
await request.close();
await browser.close();
const summary={base,viewports:sizes,pages:slugs.length,checks:checks.length,passes:checks.filter(c=>c.ok).length,failures:errors.length,errors,warnings,accessibility:visual};
await fs.writeFile('reports/browser-review.json',JSON.stringify(summary,null,2));
await fs.writeFile('reports/browser-review.txt',[`Pages: ${slugs.length}; viewports: ${Object.keys(sizes).length}; checks: ${checks.length}; passed: ${summary.passes}; failed: ${errors.length}`,'',...errors].join('\n'));
console.log(JSON.stringify({checks:summary.checks,passes:summary.passes,failures:summary.failures,errors},null,2));
if(errors.length)process.exitCode=1;
