require('./shim');
const fs=require('fs');const {getRhwpCore}=require('k-skill-rhwp/src/wasm-init');
const IN=process.argv[2], OUT=process.argv[3];
const P=(c,k,q)=>({controlIndex:c,cellIndex:k,cellParaIndex:q});
(async()=>{const core=await getRhwpCore();const d=new core.HwpDocument(new Uint8Array(fs.readFileSync(IN)));
const get=(p,path)=>{const j=JSON.stringify(path);const L=d.getCellParagraphLengthByPath(0,p,j);return L?d.getTextInCellByPath(0,p,j,0,L):''};
function setText(p,path,nt){const j=JSON.stringify(path);const old=get(p,path);if(old===nt)return;
 let a=0;while(a<old.length&&a<nt.length&&old[a]===nt[a])a++;
 let b=0;while(b<old.length-a&&b<nt.length-a&&old[old.length-1-b]===nt[nt.length-1-b])b++;
 const delN=old.length-a-b, ins=nt.slice(a,nt.length-b);
 // insert AFTER the replaced run so new chars inherit the replaced chars' formatting, then remove the old run
 if(ins){const r=JSON.parse(d.insertTextInCellByPath(0,p,j,a+delN,ins));if(!r.ok)throw new Error('ins '+JSON.stringify(r))}
 if(delN){const r=JSON.parse(d.deleteTextInCellByPath(0,p,j,a,delN));if(!r.ok)throw new Error('del '+JSON.stringify(r))}
 const now=get(p,path);if(now!==nt&&!nt.includes('  '))throw new Error(`mismatch P${p} ${j}: ${JSON.stringify(now)} != ${JSON.stringify(nt)}`);}
// put name into the space run before "(서명 / 인)"
function signName(p,path,name){const t=get(p,path);const i=t.indexOf('(서명');let s=i;while(s>0&&t[s-1]===' ')s--;
 const n=i-s, w=name.length*2, left=Math.max(2,Math.floor((n-w)/2)), right=Math.max(2,n-w-left);
 setText(p,path,t.slice(0,s)+' '.repeat(left)+name+' '.repeat(right)+t.slice(i));}
function wrapped(p,path){const j=JSON.stringify(path);const L=d.getCellParagraphLengthByPath(0,p,j);if(!L)return false;
 const r0=JSON.parse(d.getCursorRectByPath(0,p,j,0)), r1=JSON.parse(d.getCursorRectByPath(0,p,j,L));return r1.y>r0.y+2||r1.pageIndex!==r0.pageIndex}
function fit(p,path){let n=0;while(wrapped(p,path)){const t=get(p,path);let best=null;for(const m of t.matchAll(/ {2,}/g)) if(!best||m[0].length>best[0].length)best=m;
  if(!best){console.error('cannot fit',p,JSON.stringify(path),t);return}
  d.deleteTextInCellByPath(0,p,JSON.stringify(path),best.index+1,1);n++}
 if(n)console.error(`fit P${p} ${JSON.stringify(path.map(x=>[x.controlIndex,x.cellIndex,x.cellParaIndex]))}: -${n} spaces`)}
const D=JSON.parse(fs.readFileSync('data.json','utf8'));
// ---- text edits
for(const e of D.cells) setText(e.p,e.path.map(x=>P(...x)),e.text);
for(const e of D.signs) signName(e.p,e.path.map(x=>P(...x)),e.name);
if(process.env.FIT)for(const e of [...D.cells,...D.signs]) fit(e.p,e.path.map(x=>P(...x)));
if(!process.env.RHWP_STAMPS){fs.writeFileSync(OUT,Buffer.from(d.exportHwp()));console.log('text only, pages',d.pageCount());return}
// ---- stamps (after all text edits)
const SZ=3500; const results=[];
for(const e of D.signs){const path=e.path.map(x=>P(...x));const j=JSON.stringify(path);const t=get(e.p,path);const o=t.lastIndexOf('인');
 const r1=JSON.parse(d.getCursorRectByPath(0,e.p,j,o)), r2=JSON.parse(d.getCursorRectByPath(0,e.p,j,o+1));
 const cx=(r1.x+r2.x)/2*75, cy=(r1.y+r1.height/2)*75;
 const img=new Uint8Array(fs.readFileSync(`../도장/${e.name}_도장.png`));
 const res=JSON.parse(d.insertPicture(0,e.p,0,j,img,SZ,SZ,400,400,'png',`${e.name} 도장`,Math.round(cx-SZ/2),Math.round(cy-SZ/2)));
 if(!res.ok) throw new Error('pic '+JSON.stringify(res));
 const pr=JSON.parse(d.setPictureProperties(0,res.paraIdx,res.controlIdx,JSON.stringify({textWrap:'InFrontOfText',allowOverlap:true})));
 results.push({p:e.p,name:e.name,page:r1.pageIndex,res,pr:pr.ok,wrap:JSON.parse(d.getPictureProperties(0,res.paraIdx,res.controlIdx)).textWrap});}
console.log(JSON.stringify(results));
fs.writeFileSync(OUT,Buffer.from(d.exportHwp()));console.log('pages',d.pageCount());
for(let i=0;i<d.pageCount();i++) fs.writeFileSync(`page${i+1}.svg`,d.renderPageSvg(i));
})().catch(e=>{console.error(e);process.exit(1)});
