const fs=require('fs'),p=require('path');const R=process.argv[2];const sdk=require(R+'/dist/index.js');
const r=new sdk.MarkdownFeatureblockReader(),w=new sdk.MarkdownFeatureblockWriter();
(async()=>{const d=R+'/src/__tests__/data/featureblock/sc-md';
for(const f of fs.readdirSync(d)){const m=r.read(fs.readFileSync(p.join(d,f),'utf8'));const o=JSON.parse(JSON.stringify(m.toDTO()));
const v=await sdk.validator.validateJSON(o,'featureblock.schema.json');console.log(f,v.valid,(v.errors||[]).map(e=>e.instancePath+':'+JSON.stringify(e.params)).join(' | '))}
const J=process.argv[3];for(const n of['dynamic-terrain/supernatural-objects/the-throne-of-aan','monster/ajax-the-invincible/tactical-stance','monster/ajax-the-invincible/ajaxs-malice']){
const o=JSON.parse(fs.readFileSync(J+'/'+n+'.json'));const {features,flavor,metadata,...h}=o;console.log('\nPUB',n,JSON.stringify(h));
const m=new sdk.Featureblock(sdk.Featureblock.modelDTOAdapter(o));console.log('sc-md title/bullets:',w.write(m).split('\n').filter(l=>/^(#|- \*\*)/.test(l)).slice(0,5));
for(const x of features) if(/riggered/.test(x.usage||''))console.log(JSON.stringify(x).slice(0,600))}
// all-corpus: which header fields survive an sc-md round trip
let c={};const walk=q=>fs.readdirSync(q,{withFileTypes:true}).forEach(e=>{const z=p.join(q,e.name);if(e.isDirectory())return walk(z);if(!z.endsWith('.json'))return;let o;try{o=JSON.parse(fs.readFileSync(z))}catch{return}
if(!['featureblock','dynamic-terrain'].includes(o.type))return;const b=r.read(w.write(sdk.Featureblock.modelDTOAdapter(o))).toDTO();for(const k of['kind','role','terrain_type','type','stats'])if(o[k]!==undefined){c[k]=c[k]||[0,0];c[k][1]++;if(JSON.stringify(o[k])===JSON.stringify(b[k]))c[k][0]++}});walk(J);console.log('\nheader fields surviving JSON->sc-md->JSON [kept,total]',JSON.stringify(c));
})().catch(e=>{console.error(e);process.exit(1)});
