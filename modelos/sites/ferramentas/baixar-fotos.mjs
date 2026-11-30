// uso: node baixar-fotos.mjs <pasta-de-saida> <perfil-chrome-temporario> <url-instagram> [url-do-site-atual]
// so paginas publicas, sem login. As fotos do site podem precisar ser baixadas uma a uma pelo endereco original.
import {spawn} from 'node:child_process';
import fs from 'node:fs';
const out=process.argv[2], profile=process.argv[3];
const chrome=['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(p=>fs.existsSync(p));
const proc=spawn(chrome,['--headless=new','--remote-debugging-port=9344',`--user-data-dir=${profile}`,'--window-size=1280,1600','--lang=pt-BR','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let tabs;for(let i=0;i<40;i++){try{tabs=await(await fetch('http://127.0.0.1:9344/json')).json();if(tabs.find(t=>t.type==='page'))break}catch{}await sleep(300)}
const ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let id=0;const p=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);p.get(m.id)?.(m)};
const send=(method,params={})=>new Promise(r=>{const i=++id;p.set(i,r);ws.send(JSON.stringify({id:i,method,params}))});
const ev=async x=>(await send('Runtime.evaluate',{expression:x,returnByValue:true,awaitPromise:true})).result?.result?.value;
const found=new Map();
async function collect(tag){const l=await ev(`[...document.images].map(i=>({s:i.currentSrc||i.src,w:i.naturalWidth,h:i.naturalHeight,alt:i.alt}))`)||[];for(const i of l){if(i.w>=250&&i.s.startsWith('http')){const k=new URL(i.s).pathname.split('/').pop()+(tag==='gamma'?i.s.split('/').slice(-2)[0]:'');if(!found.has(k)||found.get(k).w<i.w)found.set(k,{...i,tag})}}}
await send('Page.enable');
await send('Page.navigate',{url:process.argv[4]});await sleep(7000);
for(let n=0;n<8;n++){await collect('ig');await ev(`(()=>{const c=document.querySelector('svg[aria-label="Fechar"],svg[aria-label="Close"]');c?.closest('[role=button],button')?.click();const b=[...document.querySelectorAll('span,button,div')].find(e=>/^Mostrar mais posts/.test(e.innerText||''));b?.click();window.scrollBy(0,900)})()`);await sleep(1500)}
await send('Page.navigate',{url:process.argv[5]||'about:blank'});await sleep(9000);
for(let n=0;n<14;n++){await collect('gamma');await ev(`(()=>{const els=[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+200&&/auto|scroll/.test(getComputedStyle(e).overflowY));els.forEach(e=>e.scrollTop+=900);window.scrollBy(0,900)})()`);await sleep(900)}
const man=[];let c={ig:0,gamma:0};
for(const v of found.values()){let url=v.s;if(v.tag==='gamma'){const m=url.match(/https:\/\/cdn\.gamma\.app\/.*$/);if(m)url=m[0]}
 let r=await fetch(url);if(!r.ok){url=v.s;r=await fetch(url)}if(!r.ok)continue;const type=r.headers.get('content-type')||'';if(!type.startsWith('image/'))continue;
 const name=`${v.tag}-${String(++c[v.tag]).padStart(2,'0')}.${type.includes('png')?'png':type.includes('webp')?'webp':'jpg'}`;fs.writeFileSync(`${out}/${name}`,Buffer.from(await r.arrayBuffer()));man.push({name,w:v.w,h:v.h,alt:v.alt})}
fs.writeFileSync(`${out}/manifest.json`,JSON.stringify(man,null,1));
console.log(man.map(m=>`${m.name} ${m.w}x${m.h} ${m.alt.slice(0,90)}`).join('\n'));
await send('Browser.close');ws.close();setTimeout(()=>{proc.kill();process.exit(0)},1000);
