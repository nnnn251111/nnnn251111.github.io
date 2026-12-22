// Functional tests for optional video mounting with a small fake DOM; no browser/weights required.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(__dirname + '/assets/media.js', 'utf8');
class Element {
  constructor(tag) { this.tagName = tag; this.children = []; this.attrs = {}; this.events = {}; this.dataset = {}; }
  setAttribute(key, value) { this.attrs[key] = value; }
  append(child) { this.children.push(child); }
  replaceChildren(child) { this.children = [child]; }
  addEventListener(event, listener) { this.events[event] = listener; }
  querySelector(selector) { return this.children.find(child => '.' + child.className === selector); }
}
async function run(config, reject = false, base = 'http://localhost:8768/assets/media.js') {
  const slots = ['teleoperation', 'policy-learning', 'qspi', 'lingbot', 'simulation'].map(key => {
    const slot = new Element('div'); slot.dataset.media = key; slot.children = [new Element('placeholder')]; return slot;
  });
  let request;
  const document = { currentScript: { src: base }, querySelectorAll: () => slots, createElement: tag => new Element(tag) };
  vm.runInNewContext(source, { document, URL, fetch: url => { request = String(url); return reject ? Promise.reject(new Error('offline')) : Promise.resolve({ok:true,json:()=>Promise.resolve(config)}); } });
  await new Promise(resolve => setImmediate(resolve));
  return { slots, request };
}
(async () => {
  const empty = await run({ teleoperation: { src: '' } });
  assert(empty.slots.every(slot => slot.children[0].tagName === 'placeholder'));
  const ready = await run({teleoperation:{src:'assets/videos/demo.mp4',poster:'assets/videos/poster.jpg',caption:'Real demonstration',captions:'assets/videos/demo.en.vtt'}});
  assert.equal(ready.request, 'http://localhost:8768/assets/media.json');
  const video = ready.slots[0].children[0];
  assert.equal(video.tagName, 'video'); assert.equal(video.src, 'http://localhost:8768/assets/videos/demo.mp4');
  assert.equal(video.controls, true); assert.equal(video.playsInline, true); assert.equal(video.preload, 'metadata');
  assert.equal(video.autoplay, undefined); assert.equal(video.attrs['aria-label'], 'Real demonstration');
  assert.equal(video.children[0].kind, 'captions'); assert.equal(video.children[0].src, 'http://localhost:8768/assets/videos/demo.en.vtt');
  assert.equal(ready.slots[0].dataset.state, 'ready');
  video.events.error(); video.events.error(); assert.equal(ready.slots[0].children.length, 2);
  assert.equal(ready.slots[0].children[1].attrs.role, 'status');
  for (const src of ['javascript:alert(1)', 'data:text/html,unsafe', 'http://external.example/demo.mp4']) {
    const bad = await run({qspi:{src}}); assert.equal(bad.slots[2].children[0].tagName, 'placeholder');
  }
  const external = await run({qspi:{src:'https://example.com/demo.mp4'}});
  assert.equal(external.slots[2].children[0].src,'https://example.com/demo.mp4');
  const rejected = await run({}, true); assert(rejected.slots.every(slot => slot.children[0].tagName === 'placeholder'));
  const nested = await run({qspi:{src:'assets/videos/qspi.mp4'}}, false, 'https://nnnn251111.github.io/assets/media.js');
  assert.equal(nested.slots[2].children[0].src, 'https://nnnn251111.github.io/assets/videos/qspi.mp4');
  console.log('PASS: empty/reserved slots, real video controls, paths, captions, failure handling and unsafe URL rejection');
})().catch(error => { console.error(error); process.exitCode = 1; });
