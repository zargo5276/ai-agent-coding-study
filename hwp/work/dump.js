const fs=require('fs');const {getRhwpCore}=require('k-skill-rhwp/src/wasm-init');
(async()=>{const core=await getRhwpCore();const doc=new core.HwpDocument(new Uint8Array(fs.readFileSync(process.argv[2])));
const J=s=>{try{return JSON.parse(s)}catch(e){return s}};
const S=doc.getSectionCount();console.log('pages',doc.pageCount());
for(let s=0;s<S;s++){const P=doc.getParagraphCount(s);for(let p=0;p<P;p++){const L=doc.getParagraphLength(s,p);
 const t=L?doc.getTextRange(s,p,0,L):'';const cp=J(doc.getControlTextPositions(s,p));
 console.log(`S${s}P${p} len=${L} ctrls=${JSON.stringify(cp)} :: ${JSON.stringify(t)}`);
 const n=Array.isArray(cp)?cp.length:(cp.positions||[]).length;
 for(let c=0;c<Math.max(n,3);c++){let d;try{d=J(doc.getTableDimensions(s,p,c))}catch(e){continue}
  console.log(`  TABLE c${c}`,JSON.stringify(d));
  for(let k=0;k<d.cellCount;k++){const ci=J(doc.getCellInfo(s,p,c,k));const pc=doc.getCellParagraphCount(s,p,c,k);let txt=[];
   for(let q=0;q<pc;q++){const l=doc.getCellParagraphLength(s,p,c,k,q);txt.push(l?doc.getTextInCell(s,p,c,k,q,0,l):'')}
   console.log(`   cell${k} r${ci.row}c${ci.col} rs${ci.rowSpan}cs${ci.colSpan} paras=${pc} ${JSON.stringify(txt).slice(0,400)}`)}}}}
})().catch(e=>{console.error(e);process.exit(1)});
