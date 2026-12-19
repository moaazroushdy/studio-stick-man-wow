import { chromium } from 'playwright-core';
import fs from 'fs';
const exe=process.env.HOME+'/.cache/ms-playwright/chromium-1259/chrome-linux64/chrome';
const browser=await chromium.launch({executablePath:exe,args:['--no-sandbox']});
const page=await browser.newPage({viewport:{width:1920,height:1080}});
await page.goto('file://'+process.cwd()+'/rig.html');
await page.waitForTimeout(600);
fs.mkdirSync('frames',{recursive:true});
const mode=process.argv[2]||'clip';
if(mode==='stills'){
 for(const [t,name] of [[0.6,'pose-worried'],[3.2,'pose-walk'],[4.9,'pose-place'],[7.0,'pose-point'],[9.2,'pose-thumbs']]){
  await page.evaluate(t=>window.seek(t),t);
  await page.screenshot({path:'../proof-motion/'+name+'.png'});}
}else{
 const fps=24,dur=11;
 for(let i=0;i<fps*dur;i++){await page.evaluate(t=>window.seek(t),i/fps);
  await page.screenshot({path:'frames/f'+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
}
await browser.close();console.log('done',mode);
