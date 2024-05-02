import{a as e,au as o,b as s}from"./index-cc942dae.js";function c(){const r=e({...o});async function t(){try{const a=await s.get("/api/partner/info");return r.value=a.data,a.data}catch(a){console.error(a)}}async function n(){await t()}return n(),{partnerInfo:r,getPartnerInfo:t}}export{c as u};
//# sourceMappingURL=partner-53f2520f.js.map
