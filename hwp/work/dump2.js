const fs=require('fs');const {getRhwpCore}=require('k-skill-rhwp/src/wasm-init');
(async()=>{const core=await getRhwpCore();const doc=new core.HwpDocument(new Uint8Array(fs.readFileSync(process.argv[2])));
const J=s=>JSON.parse(s);
for(const [p,c] of [[12,0],[13,0],[15,0],[15,1],[17,0],[21,0],[24,0]]){
 const pc=doc.getCellParagraphCount(0,p,c,0);console.log(`== P${p} c${c}`);
 for(let q=0;q<pc;q++){const l=doc.getCellParagraphLength(0,p,c,0,q);console.log(` q${q} len${l}: ${JSON.stringify(doc.getTextInCell(0,p,c,0,q,0,l)).slice(0,120)}`);
  for(let ic=0;ic<4;ic++){const base=[{controlIndex:c,cellIndex:0,cellParaIndex:q}];
   let d;try{d=J(doc.getTableDimensionsByPath(0,p,JSON.stringify([...base,{controlIndex:ic,cellIndex:0,cellParaIndex:0}])))}catch(e){continue}
   console.log(`   NESTED ic${ic}`,JSON.stringify(d));
   for(let k=0;k<d.cellCount;k++){const path=JSON.stringify([...base,{controlIndex:ic,cellIndex:k,cellParaIndex:0}]);
    const ci=J(doc.getCellInfoByPath(0,p,path));const n=doc.getCellParagraphCountByPath(0,p,path);const ts=[];
    for(let r=0;r<n;r++){const pp=JSON.stringify([...base,{controlIndex:ic,cellIndex:k,cellParaIndex:r}]);const L=doc.getCellParagraphLengthByPath(0,p,pp);ts.push(L?doc.getTextInCellByPath(0,p,pp,0,L):'')}
    console.log(`    cell${k} r${ci.row}c${ci.col} rs${ci.rowSpan}cs${ci.colSpan} ${JSON.stringify(ts)}`)}}}}
})().catch(e=>{console.error(e);process.exit(1)});
