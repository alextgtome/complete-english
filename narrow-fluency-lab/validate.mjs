import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
const dir=path.dirname(fileURLToPath(import.meta.url)), read=f=>fs.readFileSync(path.join(dir,f),'utf8');
const context={window:{}};
vm.runInNewContext(read('registry.js'),context);
const {cycles, durationDays, minutesPerDay}=context.window.NARROW_REGISTRY;
assert.equal(durationDays,105);assert.equal(minutesPerDay,30);assert.equal(cycles.length,5);
const manifest=JSON.parse(read('manifest.json'));
const script=read('lab.js'), ids=new Set(), globalDays=[];
for(const c of cycles){
  assert.equal(c.lessons.length,21);assert.equal(c.vocabulary.length,20);assert(c.resources.length>=3&&c.resources.length<=5);
  for(const v of c.vocabulary){
    assert(!ids.has(v.id));ids.add(v.id);
    assert(v.activeDays.length>=3);
    assert(v.spacedDays.every(d=>[1,3,7,14].includes(d-v.first)));
    for(const f of ['meaning','purpose','pattern','example','alternative','mistake','youglish'])assert(v[f],v.id+':'+f);
  }
  const resourceCounts=c.resources.map((_,i)=>c.lessons.filter(l=>l.resource===i).length);
  assert(resourceCounts.every(n=>n>=3));
  for(const l of c.lessons){
    globalDays.push(l.day);
    assert.equal(l.minutes.join(','),'10,5,15');
    assert.equal(l.target.length,3);
    assert.equal(l.benchmark,[1,7,14,21].includes(l.cycleDay));
    assert(l.cycleDay<=8||l.new.length===0);
    assert(l.objective&&l.question&&l.method&&c.resources[l.resource]);
    for(const id of l.target){const v=c.vocabulary.find(v=>v.id===id);assert(v);assert(v.first<=l.day&&v.activeDays.includes(l.day));}
    for(const id of l.review){const v=c.vocabulary.find(v=>v.id===id);assert(v.spacedDays.includes(l.day));}
    const routed=manifest.lessons[l.day];
    assert.equal(routed,'lessons/day-'+String(l.day).padStart(3,'0')+'.html');
    const html=read(routed);assert(html.includes('data-day="'+l.day+'"'));assert(html.includes('../registry.js')&&html.includes('../lab.js'));
    // Execute the real renderer in a lightweight DOM fixture, inspecting actual rendered HTML and the generated prompt.
    const root={innerHTML:''}, elems=new Map();
    function fake(id){if(!elems.has(id))elems.set(id,{addEventListener(){},dataset:{},value:'',textContent:'',querySelector(){return fake(id+'-child');}});return elems.get(id);}
    const document={body:{dataset:{day:String(l.day)}},getElementById(id){return id==='root'?root:fake(id);},querySelectorAll(){return[];},addEventListener(){}};
    vm.runInNewContext(script,{window:context.window,document,localStorage:{getItem(){return null;}},console});
    assert(root.innerHTML.includes('Day '+String(l.day).padStart(3,'0')));
    assert.equal((root.innerHTML.match(/data-timer data-seconds=/g)||[]).length,3);
    assert.equal((root.innerHTML.match(/class="chunk"/g)||[]).length,3);
    assert(root.innerHTML.includes('Total 15 minutes including final feedback and retry'));
    assert(root.innerHTML.includes('Ask one question at a time'));
    assert(root.innerHTML.includes('Opening question:'));
    assert.equal(root.innerHTML.includes('Optional benchmark'),l.benchmark);
  }
}
assert.equal(globalDays.join(','),Array.from({length:105},(_,i)=>i+1).join(','));
assert.equal(Object.keys(manifest.lessons).length,105);
console.log('PASS: all 105 static routes and rendered lesson structures; 100 expressions, 315 active retrieval placements, valid spaced reviews, repeated sources, exact timing, 20 benchmarks and 105 complete coaching prompts.');
