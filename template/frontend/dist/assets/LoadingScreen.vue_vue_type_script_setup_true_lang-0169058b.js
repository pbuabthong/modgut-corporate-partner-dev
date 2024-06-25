<<<<<<<< HEAD:template/frontend/dist/assets/LoadingScreen.vue_vue_type_script_setup_true_lang-a9e9fd30.js
import{ao as g,av as u,e as n,f as t,aq as i,h as s,d as m,u as f,t as o,i as a,F as h,D as v}from"./index-5ad66509.js";var y=`
========
import{ap as g,aw as u,e as n,f as t,ar as i,h as s,d as m,u as f,t as o,i as a,F as h,D as v}from"./index-a74e2965.js";var y=`
>>>>>>>> develop:template/frontend/dist/assets/LoadingScreen.vue_vue_type_script_setup_true_lang-0169058b.js
@layer primevue {
    .p-progress-spinner {
        position: relative;
        margin: 0 auto;
        width: 100px;
        height: 100px;
        display: inline-block;
    }

    .p-progress-spinner::before {
        content: '';
        display: block;
        padding-top: 100%;
    }

    .p-progress-spinner-svg {
        height: 100%;
        transform-origin: center center;
        width: 100%;
        position: absolute;
        top: 0;
        bottom: 0;
        left: 0;
        right: 0;
        margin: auto;
    }
}
`,w={root:"p-progress-spinner",spinner:"p-progress-spinner-svg",circle:"p-progress-spinner-circle"},S=g.extend({name:"progressspinner",css:y,classes:w}),k={name:"BaseProgressSpinner",extends:u,props:{strokeWidth:{type:String,default:"2"},fill:{type:String,default:"none"},animationDuration:{type:String,default:"2s"}},style:S,provide:function(){return{$parentInstance:this}}},p={name:"ProgressSpinner",extends:k,computed:{svgStyle:function(){return{"animation-duration":this.animationDuration}}}},x=["fill","stroke-width"];function _(e,r,l,c,P,d){return n(),t("div",i({class:e.cx("root"),role:"progressbar"},e.ptm("root"),{"data-pc-name":"progressspinner"}),[(n(),t("svg",i({class:e.cx("spinner"),viewBox:"25 25 50 50",style:d.svgStyle},e.ptm("spinner")),[s("circle",i({class:e.cx("circle"),cx:"50",cy:"50",r:"20",fill:e.fill,"stroke-width":e.strokeWidth,strokeMiterlimit:"10"},e.ptm("circle")),null,16,x)],16))],16)}p.render=_;const b={class:"tw-text-center tw-py-6"},B={key:0,class:"tw-flex tw-items-center tw-justify-center tw-gap-3 tw-text-slate-400"},$=s("i",{class:"fa-solid fa-circle-exclamation fa-3x"},null,-1),D={class:"tw-mt-2 tw-text-slate-500"},L=m({__name:"LoadingScreen",props:{label:{type:String},isError:{type:Boolean,default:!1}},setup(e){const{t:r}=f();return(l,c)=>(n(),t("div",b,[e.isError?(n(),t("div",B,[$,s("span",null,o(a(r)("error.cannotLoadData")),1)])):(n(),t(h,{key:1},[v(a(p),{strokeWidth:"4",animaitonDuration:"1s",class:"tw-w-16 tw-h-16"}),s("div",D,o(e.label||a(r)("instruction.isLoading")),1)],64))]))}});export{L as _};
<<<<<<<< HEAD:template/frontend/dist/assets/LoadingScreen.vue_vue_type_script_setup_true_lang-a9e9fd30.js
//# sourceMappingURL=LoadingScreen.vue_vue_type_script_setup_true_lang-a9e9fd30.js.map
========
//# sourceMappingURL=LoadingScreen.vue_vue_type_script_setup_true_lang-0169058b.js.map
>>>>>>>> develop:template/frontend/dist/assets/LoadingScreen.vue_vue_type_script_setup_true_lang-0169058b.js
