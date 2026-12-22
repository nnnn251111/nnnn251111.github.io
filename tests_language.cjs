const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(__dirname + '/assets/language.js', 'utf8');
function run(saved, blocked = false) {
  const attributes = (values) => ({ getAttribute: key => values[key] });
  const buttons = ['zh-CN', 'en'].map(language => ({dataset:{setLanguage:language},attrs:{},
    setAttribute(key,value){this.attrs[key]=value;},addEventListener(event,fn){this[event]=fn;} }));
  const title = attributes({'data-title-zh':'项目 | Niu Tao','data-title-en':'Projects | Niu Tao'});
  const description = attributes({'data-description-zh':'项目介绍','data-description-en':'Project details'});
  const storage = {value:saved,getItem(){if(blocked)throw Error('disabled');return this.value;},setItem(key,value){if(blocked)throw Error('disabled');this.value=value;}};
  const document = {documentElement:{},readyState:'loading',title:'Initial',
    querySelector:selector => selector === 'title' ? title : description,
    querySelectorAll:()=>buttons,addEventListener(event,fn){this[event]=fn;} };
  vm.runInNewContext(source,{document,localStorage:storage});
  const initial=document.documentElement.lang;
  document.DOMContentLoaded();
  return {document,buttons,description,storage,initial};
}
const zh=run(null);
assert.equal(zh.initial,'zh-CN');assert.equal(zh.document.title,'项目 | Niu Tao');
assert.equal(zh.buttons[0].attrs['aria-pressed'],'true');
zh.buttons[1].click();
assert.equal(zh.document.documentElement.lang,'en');assert.equal(zh.document.title,'Projects | Niu Tao');
assert.equal(zh.description.content,'Project details');assert.equal(zh.storage.value,'en');
assert.equal(zh.buttons[0].attrs['aria-pressed'],'false');assert.equal(zh.buttons[1].attrs['aria-pressed'],'true');
const next=run(zh.storage.value);assert.equal(next.initial,'en');
next.buttons[0].click();assert.equal(next.storage.value,'zh-CN');
assert.equal(run('invalid').initial,'zh-CN');
const blocked=run('en',true);blocked.buttons[1].click();assert.equal(blocked.document.documentElement.lang,'en');
console.log('PASS: default/saved language, switching both ways, metadata, button state, navigation preference and blocked storage');
