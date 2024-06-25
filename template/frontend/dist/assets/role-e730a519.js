<<<<<<<< HEAD:template/frontend/dist/assets/role-e730a519.js
import{b as r,W as o}from"./index-5ad66509.js";let t=!1;const s={"Super Super Admin":1,"Super Admin":2,Admin:3,"Site Admin":4,Doctor:5,Nurse:6};async function a(){try{if(t)return;const e=await r.get("/api/staff_account/role/ids",o());Object.assign(s,e.data),t=!0}catch(e){console.error("Cannot get role IDs, default role IDs will be used",e)}}a();export{s as R};
//# sourceMappingURL=role-e730a519.js.map
========
import{b as r,W as o}from"./index-a74e2965.js";let t=!1;const s={"Super Super Admin":1,"Super Admin":2,Admin:3,"Site Admin":4,Doctor:5,Nurse:6};async function a(){try{if(t)return;const e=await r.get("/api/staff_account/role/ids",o());Object.assign(s,e.data),t=!0}catch(e){console.error("Cannot get role IDs, default role IDs will be used",e)}}a();export{s as R};
//# sourceMappingURL=role-421e4d5e.js.map
>>>>>>>> develop:template/frontend/dist/assets/role-421e4d5e.js
