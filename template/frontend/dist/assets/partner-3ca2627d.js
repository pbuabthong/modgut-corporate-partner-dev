import{a as e,au as o,b as s}from"./index-5a7e074c.js";function c(){const r=e({...o});async function t(){try{const a=await s.get("/api/partner/info");return r.value=a.data,a.data}catch(a){console.error(a)}}async function n(){await t()}return n(),{partnerInfo:r,getPartnerInfo:t}}export{c as u};
//# sourceMappingURL=partner-3ca2627d.js.map
