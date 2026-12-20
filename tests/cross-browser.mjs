import {chromium, firefox, webkit} from 'playwright';
import fs from 'node:fs/promises';
const engines={chromium,firefox,webkit};
const slugs=['','research','portfolio','software','publications','experience','education','cv','contact'];
const sizes={laptop:[1280,800],mobile:[390,844],small:[320,640]};
const result={browsers:[],checks:0,passes:0,failures:[]};
for(const [name,engine] of Object.entries(engines)){
  let browser;
  try{browser=await engine.launch({headless:true});}catch(e){result.failures.push(name+' launch '+String(e));continue;}
  result.browsers.push(name);
  for(const [size,[width,height]] of Object.entries(sizes)){
    const ctx=await browser.newContext({viewport:{width,height},reducedMotion:'reduce'}),page=await ctx.newPage();
    for(const slug of slugs){
      const label=name+' '+size+' '+(slug||'home');
      try{
        const r=await page.goto('http://127.0.0.1:8765/'+(slug?slug+'/':''),{waitUntil:'domcontentloaded',timeout:20000});
        const data=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth-window.innerWidth,h1:document.querySelectorAll('h1').length,nav:!!document.querySelector('#primary-links'),stylesheet:!![...document.styleSheets].find(s=>s.href?.includes('style.css'))}));
        const ok=r.ok()&&data.overflow<=1&&data.h1===1&&data.nav&&data.stylesheet;
        result.checks++;if(ok)result.passes++;else result.failures.push(label+' '+JSON.stringify(data)+' HTTP '+r.status());
      }catch(e){result.checks++;result.failures.push(label+' '+String(e));}
    }
    await page.goto('http://127.0.0.1:8765/',{waitUntil:'domcontentloaded'});
    if(width<=760){
      try{
        const button=page.locator('[data-menu-toggle]');
        await button.click();
        const opened=await button.getAttribute('aria-expanded')==='true';
        await page.locator('#primary-links a[href="/contact/"]').click();
        const changed=new URL(page.url()).pathname==='/contact/';
        result.checks++;if(opened&&changed)result.passes++;else result.failures.push(name+' '+size+' menu navigation');
      }catch(e){result.checks++;result.failures.push(name+' '+size+' navigation '+String(e));}
    }
    await ctx.close();
  }
  await browser.close();
}
await fs.mkdir('reports',{recursive:true});
await fs.writeFile('reports/cross-browser.json',JSON.stringify(result,null,2));
console.log(JSON.stringify(result,null,2));
if(result.failures.length)process.exitCode=1;
