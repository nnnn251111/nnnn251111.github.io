const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(__dirname + '/assets/media.js','utf8');
class Element {
  constructor(tag){this.tagName=tag;this.children=[];this.attrs={};this.events={};this.dataset={};this.paused=true;this.currentTime=0;}
  setAttribute(k,v){this.attrs[k]=v;}
  append(...nodes){this.children.push(...nodes);}
  replaceChildren(...nodes){this.children=nodes;}
  addEventListener(e,f){this.events[e]=f;}
  pause(){this.paused=true;this.events.pause?.();}
  play(){this.paused=false;this.events.play?.();return Promise.resolve();}
}
async function run(config,{reduced=false,reject=false}={}) {
 const slots=['teleoperation','policy-learning','qspi','lingbot','simulation'].map(key=>{const e=new Element('div');e.dataset.media=key;e.children=[new Element('placeholder')];return e;});
 const hero=new Element('video'),toggle=new Element('button'),chapters=Array.from({length:4},()=>new Element('button'));
 const document={currentScript:{src:'https://nnnn251111.github.io/assets/media.js'},
 querySelectorAll:s=>s==='[data-media]'?slots:chapters,
 querySelector:s=>s==='[data-hero-video]'?hero:toggle,
 createElement:t=>new Element(t),addEventListener(e,f){this[e]=f;}};
 vm.runInNewContext(source,{document,URL,window:{matchMedia:()=>({matches:reduced})},fetch:()=>reject?Promise.reject(Error('offline')):Promise.resolve({ok:true,json:()=>Promise.resolve(config)})});
 await new Promise(resolve=>setImmediate(resolve));
 return {slots,hero,toggle,chapters,document};
}
const clip=(name)=>({src:`assets/videos/${name}.mp4`,poster:`assets/posters/${name}.jpg`,title:{zh:name,en:name}});
(async()=>{
 const empty=await run({});assert(empty.slots.every(s=>s.children[0].tagName==='placeholder'));
 const c={teleoperation:{clips:[clip('one'),clip('two')]},hero:{src:'assets/videos/hero-loop.mp4',chapters:[0,8,16,24].map(start=>({start}))}};
 const r=await run(c),slot=r.slots[0],video=slot.children[0].children[0],buttons=slot.children[2].children;
 assert.equal(video.controls,true);assert.equal(video.muted,true);assert.equal(video.paused,true);assert.equal(video.preload,'none');
 assert.equal(video.src,'https://nnnn251111.github.io/assets/videos/one.mp4');
 buttons[1].events.click();assert.equal(video.src,'https://nnnn251111.github.io/assets/videos/two.mp4');assert.equal(video.paused,false);assert.equal(buttons[1].attrs['aria-pressed'],'true');
 buttons[0].events.click();video.events.ended();assert.equal(video.src,'https://nnnn251111.github.io/assets/videos/two.mp4');
 video.events.ended();assert.equal(video.src,'https://nnnn251111.github.io/assets/videos/two.mp4');
 assert.equal(r.hero.muted,true);assert.equal(r.hero.loop,true);assert.equal(r.hero.paused,false);
 r.chapters[2].events.click();assert.equal(r.hero.currentTime,16);
 r.hero.events.timeupdate();assert.equal(r.chapters[2].attrs['aria-pressed'],'true');
 r.toggle.events.click();assert.equal(r.hero.paused,true);
 r.document.hidden=true;r.document.visibilitychange();assert.equal(r.hero.paused,true);
 assert.equal((await run(c,{reduced:true})).hero.paused,true);
 const blocked=await run({qspi:{clips:[{...clip('bad'),src:'javascript:alert(1)'}]}});assert.equal(blocked.slots[2].children[0].tagName,'placeholder');
 const badHTTP=await run({qspi:{clips:[{...clip('bad'),src:'http://outside.example/a.mp4'}]}});assert.equal(badHTTP.slots[2].children[0].tagName,'placeholder');
 const failure=await run(c,{reject:true});assert(failure.slots.every(s=>s.children[0].tagName==='placeholder'));
 console.log('PASS: playlists/order/selection/advance, no project autoplay, hero chapters/pause/reduced motion, unsafe URLs and offline fallback');
})().catch(e=>{console.error(e);process.exitCode=1;});
