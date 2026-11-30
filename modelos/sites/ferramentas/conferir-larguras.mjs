// uso: node conferir-larguras.mjs <perfil-chrome-temporario> <url-local-do-site>   (precisa de um servidor local ligado)
// mede, em varias larguras, palavras partidas em duas linhas e rolagem lateral
import {spawn} from 'node:child_process';
const proc=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port=9345',`--user-data-dir=${process.argv[2]}`,'about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));let t;
for(let i=0;i<40;i++){try{t=(await(await fetch('http://127.0.0.1:9345/json')).json()).find(x=>x.type==='page');if(t)break}catch{}await sleep(300)}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const p=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);p.get(m.id)?.(m)};
const send=(method,params={})=>new Promise(r=>{const i=++id;p.set(i,r);ws.send(JSON.stringify({id:i,method,params}))});
for(const w of [320,360,390,430,640,768,820,912,1024,1100,1180,1280,1366,1440,1920]){
 await send('Emulation.setDeviceMetricsOverride',{width:w,height:w<700?800:768,deviceScaleFactor:1,mobile:w<700});
 await send('Page.navigate',{url:process.argv[3]||'http://127.0.0.1:8123/publicar/index.html'});await sleep(1800);
 const r=await send('Runtime.evaluate',{returnByValue:true,expression:`(()=>{const bad=[];for(const el of document.querySelectorAll('h1,h2,h3,p,a.btn,dt,dd,address')){const tw=document.createTreeWalker(el,4);let n;while(n=tw.nextNode()){const re=/[^ -]+/g;let m;while(m=re.exec(n.data)){const g=document.createRange();g.setStart(n,m.index);g.setEnd(n,m.index+m[0].length);const tops=new Set([...g.getClientRects()].map(x=>Math.round(x.top)));if(tops.size>1)bad.push(m[0])}}}return JSON.stringify({overflow:document.documentElement.scrollWidth-innerWidth,partidas:[...new Set(bad)]})})()`});
 console.log(w, r.result.result.value);
}
await send('Browser.close');setTimeout(()=>{proc.kill();process.exit(0)},800);
