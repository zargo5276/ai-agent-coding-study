const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
const ctx=createCanvas(10,10).getContext('2d');
const MAP={'맑은 고딕':'Malgun Gothic','바탕':'Batang','바탕체':'BatangChe','굴림':'Gulim','굴림체':'GulimChe','돋움':'Dotum','돋움체':'DotumChe','궁서':'Gungsuh','함초롬바탕':'HCR Batang','함초롬돋움':'HCR Dotum','한컴바탕':'HCR Batang','한양신명조':'HYSinMyeongJo-Medium','신명조':'HYSinMyeongJo-Medium','휴먼명조':'HCR Batang','HY견고딕':'HYGothic-Extra','HY중고딕':'HYGothic-Medium','HY헤드라인M':'HYHeadLine-Medium','HY견명조':'HYMyeongJo-Extra','HY신명조':'HYSinMyeongJo-Medium','한양중고딕':'HYGothic-Medium','중고딕':'HYGothic-Medium','견고딕':'HYGothic-Extra'};
const seen=new Set();const cache=new Map();
globalThis.measureTextWidth=(font,text)=>{let f=String(font||'');
  for(const [k,v] of Object.entries(MAP)) f=f.split(`"${k}"`).join(`"${v}"`).split(`'${k}'`).join(`"${v}"`);
  if(process.env.SHIMLOG&&!seen.has(font)){seen.add(font);console.error('FONT',font,'->',f)}
  const key=f+'\u0000'+text; let w=cache.get(key); if(w!==undefined) return w;
  ctx.font=f; w=ctx.measureText(String(text||'')).width; cache.set(key,w); return w;};
