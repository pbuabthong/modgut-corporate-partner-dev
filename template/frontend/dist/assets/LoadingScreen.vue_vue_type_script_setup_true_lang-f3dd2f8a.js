import{ad as g,a3 as u,o as t,c as n,a4 as a,b as s,d as m,u as f,t as o,e as i,F as h,s as y}from"./index-106b4ec0.js";var v=`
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
`,w={root:"p-progress-spinner",spinner:"p-progress-spinner-svg",circle:"p-progress-spinner-circle"},S=g(v,{name:"progressspinner",manual:!0}),k=S.load,x={name:"BaseProgressSpinner",extends:u,props:{strokeWidth:{type:String,default:"2"},fill:{type:String,default:"none"},animationDuration:{type:String,default:"2s"}},css:{classes:w,loadStyle:k},provide:function(){return{$parentInstance:this}}},l={name:"ProgressSpinner",extends:x,computed:{svgStyle:function(){return{"animation-duration":this.animationDuration}}}},_=["fill","stroke-width"];function b(e,r,p,c,L,d){return t(),n("div",a({class:e.cx("root"),role:"progressbar"},e.ptm("root"),{"data-pc-name":"progressspinner"}),[(t(),n("svg",a({class:e.cx("spinner"),viewBox:"25 25 50 50",style:d.svgStyle},e.ptm("spinner")),[s("circle",a({class:e.cx("circle"),cx:"50",cy:"50",r:"20",fill:e.fill,"stroke-width":e.strokeWidth,strokeMiterlimit:"10"},e.ptm("circle")),null,16,_)],16))],16)}l.render=b;const $={class:"tw-text-center tw-py-6"},B={key:0,class:"tw-flex tw-items-center tw-justify-center tw-gap-3 tw-text-slate-400"},D=s("i",{class:"fa-solid fa-circle-exclamation fa-3x"},null,-1),E={class:"tw-mt-2 tw-text-slate-500"},W=m({__name:"LoadingScreen",props:{label:{type:String},isError:{type:Boolean,default:!1}},setup(e){const{t:r}=f();return(p,c)=>(t(),n("div",$,[e.isError?(t(),n("div",B,[D,s("span",null,o(i(r)("error.cannotLoadData")),1)])):(t(),n(h,{key:1},[y(i(l),{strokeWidth:"4",animaitonDuration:"1s",class:"tw-w-16 tw-h-16"}),s("div",E,o(e.label||i(r)("instruction.isLoading")),1)],64))]))}});export{W as _};
//# sourceMappingURL=LoadingScreen.vue_vue_type_script_setup_true_lang-f3dd2f8a.js.map
