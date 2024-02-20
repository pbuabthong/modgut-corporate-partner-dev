import{s as Ee}from"./message.esm-74cd8f15.js";import{N as D,ai as Be,T as M,o as d,c as g,F as R,h as re,O as y,b as p,H as A,A as L,b3 as Qe,aV as Ve,b4 as He,b5 as Ne,y as P,V as ze,k as V,d as W,u as oe,x as S,B as C,n as H,L as Fe,W as Ke,t as x,e as v,s as T,q as _,i as ue,a9 as Re,m as De,p as Me,w as Q,a2 as We,a6 as te,a0 as Ue,_ as ae}from"./index-b3296b65.js";import{_ as Ye}from"./LoadingScreen.vue_vue_type_script_setup_true_lang-29597137.js";import{_ as Ge}from"./Container.vue_vue_type_script_setup_true_lang-8b277cab.js";import{_ as ie}from"./Dialog.vue_vue_type_script_setup_true_lang-75a05714.js";import{u as Je,A as Xe}from"./error-bfdab6fb.js";import{s as le}from"./screen-33eb472b.js";import{u as se}from"./loading-18ff13e4.js";import{u as Ze}from"./dirty-531e436a.js";var en=`
@layer primevue {
    .p-timeline {
        display: flex;
        flex-grow: 1;
        flex-direction: column;
    }

    .p-timeline-left .p-timeline-event-opposite {
        text-align: right;
    }

    .p-timeline-left .p-timeline-event-content {
        text-align: left;
    }

    .p-timeline-right .p-timeline-event {
        flex-direction: row-reverse;
    }

    .p-timeline-right .p-timeline-event-opposite {
        text-align: left;
    }

    .p-timeline-right .p-timeline-event-content {
        text-align: right;
    }

    .p-timeline-vertical.p-timeline-alternate .p-timeline-event:nth-child(even) {
        flex-direction: row-reverse;
    }

    .p-timeline-vertical.p-timeline-alternate .p-timeline-event:nth-child(odd) .p-timeline-event-opposite {
        text-align: right;
    }

    .p-timeline-vertical.p-timeline-alternate .p-timeline-event:nth-child(odd) .p-timeline-event-content {
        text-align: left;
    }

    .p-timeline-vertical.p-timeline-alternate .p-timeline-event:nth-child(even) .p-timeline-event-opposite {
        text-align: left;
    }

    .p-timeline-vertical.p-timeline-alternate .p-timeline-event:nth-child(even) .p-timeline-event-content {
        text-align: right;
    }

    .p-timeline-event {
        display: flex;
        position: relative;
        min-height: 70px;
    }

    .p-timeline-event:last-child {
        min-height: 0;
    }

    .p-timeline-event-opposite {
        flex: 1;
        padding: 0 1rem;
    }

    .p-timeline-event-content {
        flex: 1;
        padding: 0 1rem;
    }

    .p-timeline-event-separator {
        flex: 0;
        display: flex;
        align-items: center;
        flex-direction: column;
    }

    .p-timeline-event-marker {
        display: flex;
        align-self: baseline;
    }

    .p-timeline-event-connector {
        flex-grow: 1;
    }

    .p-timeline-horizontal {
        flex-direction: row;
    }

    .p-timeline-horizontal .p-timeline-event {
        flex-direction: column;
        flex: 1;
    }

    .p-timeline-horizontal .p-timeline-event:last-child {
        flex: 0;
    }

    .p-timeline-horizontal .p-timeline-event-separator {
        flex-direction: row;
    }

    .p-timeline-horizontal .p-timeline-event-connector {
        width: 100%;
    }

    .p-timeline-bottom .p-timeline-event {
        flex-direction: column-reverse;
    }

    .p-timeline-horizontal.p-timeline-alternate .p-timeline-event:nth-child(even) {
        flex-direction: column-reverse;
    }
}
`,nn={root:function(r){var a=r.props;return["p-timeline p-component","p-timeline-"+a.align,"p-timeline-"+a.layout]},event:"p-timeline-event",opposite:"p-timeline-event-opposite",separator:"p-timeline-event-separator",marker:"p-timeline-event-marker",connector:"p-timeline-event-connector",content:"p-timeline-event-content"},tn=D.extend({name:"timeline",css:en,classes:nn}),an={name:"BaseTimeline",extends:M,props:{value:null,align:{mode:String,default:"left"},layout:{mode:String,default:"vertical"},dataKey:null},style:tn,provide:function(){return{$parentInstance:this}}},ce={name:"Timeline",extends:an,methods:{getKey:function(r,a){return this.dataKey?Be.resolveFieldData(r,this.dataKey):a},getPTOptions:function(r,a){return this.ptm(r,{context:{index:a,count:this.value.length}})}}};function ln(e,r,a,q,b,u){return d(),g("div",y({class:e.cx("root")},e.ptm("root"),{"data-pc-name":"timeline"}),[(d(!0),g(R,null,re(e.value,function(m,o){return d(),g("div",y({key:u.getKey(m,o),class:e.cx("event")},u.getPTOptions("event",o)),[p("div",y({class:e.cx("opposite",{index:o})},u.getPTOptions("opposite",o)),[A(e.$slots,"opposite",{item:m,index:o})],16),p("div",y({class:e.cx("separator")},u.getPTOptions("separator",o)),[A(e.$slots,"marker",{item:m,index:o},function(){return[p("div",y({class:e.cx("marker")},u.getPTOptions("marker",o)),null,16)]}),o!==e.value.length-1?A(e.$slots,"connector",{key:0,item:m,index:o},function(){return[p("div",y({class:e.cx("connector")},u.getPTOptions("connector",o)),null,16)]}):L("",!0)],16),p("div",y({class:e.cx("content")},u.getPTOptions("content",o)),[A(e.$slots,"content",{item:m,index:o})],16)],16)}),128))],16)}ce.render=ln;var sn=`
@layer primevue {
    .p-inline-message {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        vertical-align: top;
    }
    
    .p-inline-message-icon {
        flex-shrink: 0;
    }

    .p-inline-message-icon-only .p-inline-message-text {
        visibility: hidden;
        width: 0;
    }

    .p-fluid .p-inline-message {
        display: flex;
    }
}
`,rn={root:function(r){var a=r.props,q=r.instance;return["p-inline-message p-component p-inline-message-"+a.severity,{"p-inline-message-icon-only":!q.$slots.default}]},icon:function(r){var a=r.props;return["p-inline-message-icon",a.icon]},text:"p-inline-message-text"},on=D.extend({name:"inlinemessage",css:sn,classes:rn}),un={name:"BaseInlineMessage",extends:M,props:{severity:{type:String,default:"error"},icon:{type:String,default:void 0}},style:on,provide:function(){return{$parentInstance:this}}},pe={name:"InlineMessage",extends:un,timeout:null,data:function(){return{visible:!0}},mounted:function(){var r=this;this.sticky||setTimeout(function(){r.visible=!1},this.life)},computed:{iconComponent:function(){return{info:Qe,success:Ve,warn:He,error:Ne}[this.severity]}}};function cn(e,r,a,q,b,u){return d(),g("div",y({role:"alert","aria-live":"assertive","aria-atomic":"true",class:e.cx("root")},e.ptm("root")),[A(e.$slots,"icon",{},function(){return[(d(),P(ze(e.icon?"span":u.iconComponent),y({class:e.cx("icon")},e.ptm("icon")),null,16,["class"]))]}),p("span",y({class:e.cx("text")},e.ptm("text")),[A(e.$slots,"default",{},function(){return[V(" ")]})],16)],16)}pe.render=cn;const pn={class:"tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center"},dn=["onClick"],vn=p("i",{class:"fa-solid fa-check"},null,-1),mn=[vn],hn=["onClick"],fn={class:"tw-text-slate-500 tw-text-xs"},bn=W({__name:"VerticalTimeline",props:{events:{type:Array,required:!0},passedEvents:{type:Array,default:[]},currentIndex:{type:Number,default:-1}},emits:["click"],setup(e,{emit:r}){const a=e,q=r,{t:b}=oe();function u(f){return a.passedEvents.includes(f)}function m(f){return a.currentIndex===f}function o(f){a.events[f].isLink&&q("click",f)}return(f,s)=>(d(),g("div",null,[S(v(ce),{value:e.events,class:"w-full"},{marker:C(c=>[p("div",pn,[p("div",{onClick:j=>o(c.index),class:H([{"tw-border-emerald-700 tw-animate-pulse":m(c.index),"tw-bg-emerald-500 tw-border-emerald-500 tw-text-white":u(c.index),"tw-bg-slate-200":!u(c.index),"tw-cursor-pointer":c.item.isLink},"sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"])},[Fe(p("span",null,mn,512),[[Ke,u(c.index)]])],10,dn)])]),content:C(c=>[p("span",{onClick:j=>o(c.index),class:H({"tw-cursor-pointer tw-underline":c.item.isLink})},x(v(b)(c.item.title)||" "),11,hn),p("div",fn,x(v(b)(c.item.subtitle)||" "),1)]),_:1},8,["value"])]))}});var yn=`
@layer primevue {
    .p-progressbar {
        position: relative;
        overflow: hidden;
    }

    .p-progressbar-determinate .p-progressbar-value {
        height: 100%;
        width: 0%;
        position: absolute;
        display: none;
        border: 0 none;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
    }

    .p-progressbar-determinate .p-progressbar-label {
        display: inline-flex;
    }

    .p-progressbar-determinate .p-progressbar-value-animate {
        transition: width 1s ease-in-out;
    }

    .p-progressbar-indeterminate .p-progressbar-value::before {
        content: '';
        position: absolute;
        background-color: inherit;
        top: 0;
        left: 0;
        bottom: 0;
        will-change: left, right;
        -webkit-animation: p-progressbar-indeterminate-anim 2.1s cubic-bezier(0.65, 0.815, 0.735, 0.395) infinite;
        animation: p-progressbar-indeterminate-anim 2.1s cubic-bezier(0.65, 0.815, 0.735, 0.395) infinite;
    }

    .p-progressbar-indeterminate .p-progressbar-value::after {
        content: '';
        position: absolute;
        background-color: inherit;
        top: 0;
        left: 0;
        bottom: 0;
        will-change: left, right;
        -webkit-animation: p-progressbar-indeterminate-anim-short 2.1s cubic-bezier(0.165, 0.84, 0.44, 1) infinite;
        animation: p-progressbar-indeterminate-anim-short 2.1s cubic-bezier(0.165, 0.84, 0.44, 1) infinite;
        -webkit-animation-delay: 1.15s;
        animation-delay: 1.15s;
    }

    @-webkit-keyframes p-progressbar-indeterminate-anim {
        0% {
            left: -35%;
            right: 100%;
        }
        60% {
            left: 100%;
            right: -90%;
        }
        100% {
            left: 100%;
            right: -90%;
        }
    }
    @keyframes p-progressbar-indeterminate-anim {
        0% {
            left: -35%;
            right: 100%;
        }
        60% {
            left: 100%;
            right: -90%;
        }
        100% {
            left: 100%;
            right: -90%;
        }
    }

    @-webkit-keyframes p-progressbar-indeterminate-anim-short {
        0% {
            left: -200%;
            right: 100%;
        }
        60% {
            left: 107%;
            right: -8%;
        }
        100% {
            left: 107%;
            right: -8%;
        }
    }
    @keyframes p-progressbar-indeterminate-anim-short {
        0% {
            left: -200%;
            right: 100%;
        }
        60% {
            left: 107%;
            right: -8%;
        }
        100% {
            left: 107%;
            right: -8%;
        }
    }
}
`,gn={root:function(r){var a=r.instance;return["p-progressbar p-component",{"p-progressbar-determinate":a.determinate,"p-progressbar-indeterminate":a.indeterminate}]},container:"p-progressbar-indeterminate-container",value:"p-progressbar-value p-progressbar-value-animate",label:"p-progressbar-label"},wn=D.extend({name:"progressbar",css:yn,classes:gn}),qn={name:"BaseProgressBar",extends:M,props:{value:{type:Number,default:null},mode:{type:String,default:"determinate"},showValue:{type:Boolean,default:!0}},style:wn,provide:function(){return{$parentInstance:this}}},de={name:"ProgressBar",extends:qn,computed:{progressStyle:function(){return{width:this.value+"%",display:"flex"}},indeterminate:function(){return this.mode==="indeterminate"},determinate:function(){return this.mode==="determinate"}}},_n=["aria-valuenow"];function kn(e,r,a,q,b,u){return d(),g("div",y({role:"progressbar",class:e.cx("root"),"aria-valuemin":"0","aria-valuenow":e.value,"aria-valuemax":"100"},e.ptm("root")),[u.determinate?(d(),g("div",y({key:0,class:e.cx("value"),style:u.progressStyle},e.ptm("value")),[e.value!=null&&e.value!==0&&e.showValue?(d(),g("div",y({key:0,class:e.cx("label")},e.ptm("label")),[A(e.$slots,"default",{},function(){return[V(x(e.value+"%"),1)]})],16)):L("",!0)],16)):L("",!0),u.indeterminate?(d(),g("div",y({key:1,class:e.cx("container")},e.ptm("container")),[p("div",y({class:e.cx("value")},e.ptm("value")),null,16)],16)):L("",!0)],16,_n)}de.render=kn;const xn={class:"tw-my-6"},Tn=W({__name:"ProgressBar",props:{value:{type:Number,default:-1}},setup(e){return(r,a)=>(d(),g("div",xn,[S(v(de),{value:e.value},null,8,["value"])]))}}),$n=[{q1_1:{question:{th:"ท่านเลือกรับประทานอาหารประเภทใดเป็นหลัก (เลือกตอบได้เพียง 1 ข้อ)",en:"What is your main food? (select only 1 choice)"},type:"radio",required:!0,choices:[{label:{th:"ผักและผลไม้",en:"vegetables and fruits"},value:"ผักและผลไม้"},{label:{th:"เนื้อสัตว์",en:"meat"},value:"เนื้อสัตว์"},{label:{th:"อาหารทะเล",en:"seafood"},value:"อาหารทะเล"},{label:{th:"อาหารเจ",en:"strict vegetarian food (j-food)"},value:"อาหารเจ",superscript:!0},{label:{th:"อาหารมังสวิรัติ",en:"vegetarian food"},value:"อาหารมังสวิรัติ"},{label:{th:"อาหารประเภทแป้ง (เช่น ข้าว ก๋วยเตี๋ยว และขนมปัง)",en:"carbohydrates (e.g. rice, noodle, and bread)"},value:"อาหารประเภทแป้ง"},{label:{th:"อาหารคีโต (คือ ลดคาร์โบไฮเดรตลงเหลือไม่เกิน 50 กรัมต่อวัน และเพิ่มปริมาณโปรตีนและไขมัน)",en:"keto food"},value:"อาหารคีโต"}],answer:null,descriptionType:"info",description:{th:"",en:"(1) vegetarian food (j-food): abtrain from the comsumption of animal-related diet and vegetables that have a strong flavor, such as garlic, red onions, green onions, chinese chives and parsley."}},q1_2:{question:{th:"ท่านรับประทานอาหารที่มีส่วนผสมของ นม เนย และชีส บ่อยเพียงใด เช่น ไอศครีม คุกกี้ ขนมปังบิสกิต ขนมปังกรอบ",en:"How often do you have food containing cow milk, butter, and cheese? (e.g., ice cream, cookies, biscuits, crackers)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_3:{question:{th:"ท่านรับประทานขนมขบเคี้ยวบ่อยเพียงใด",en:"How often do you have snacks?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_4:{question:{th:"ท่านรับประทานของหวานบ่อยเพียงใด เช่น ขนมไทย ลูกอม",en:"How often do you have sweets (e.g., Thai dessert, candy)?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_5:{question:{th:"ท่านรับประทานอาหารสำเร็จรูปและเนื้อสัตว์แปรรูปบ่อยเพียงใด เช่น บะหมี่กึ่งสำเร็จรูป ไส้กรอก กุนเชียง หมูยอ ปูอัด ลูกชิ้น",en:"How often do you have instant food and processed meat? (e.g., instant noodle, sausage, Chinese fat sausage, Vietnamese sausage, crab stick, meat ball)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_6:{question:{th:"ในแต่ละวัน ท่านดื่มน้ำมากแค่ไหน",en:"How much water do you drink in a day?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 แก้ว",en:"less than 5 glasses"},value:"น้อยกว่า 5 แก้ว"},{label:{th:"ประมาณ 5 แก้ว",en:"about 5 glasses"},value:"ประมาณ 5 แก้ว"},{label:{th:"ประมาณ 6 แก้ว",en:"about 6 glasses"},value:"ประมาณ 6 แก้ว"},{label:{th:"ประมาณ 8 แก้ว",en:"about 8 glasses"},value:"ประมาณ 8 แก้ว"},{label:{th:"มากกว่า 8 แก้ว",en:"more than 8 glasses"},value:"มากกว่า 8 แก้ว"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_7:{question:{th:"ท่านดื่มเครื่องดื่มที่มีน้ำตาลเป็นส่วนผสมบ่อยเพียงใด เช่น น้ำอัดลม น้ำผลไม้ ชานมไข่มุก กาแฟเย็น ชาเย็น",en:"How often do you have sugary drinks? (e.g., soft drink, juice, bubble milk tea, iced coffee, iced tea)"},type:"radio",required:!0,choices:[{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_8:{question:{th:"ท่านรับประทานอาหารโปรไบโอติกส์ประเภทใดบ้าง (กรุณาข้ามข้อนี้ไป หากท่านไม่ได้รับประทาน)",en:"What kind of probiotics do you take? (Skip this question if you do not take)"},type:"checkbox",required:!1,choices:[{label:{th:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด",en:"Probiotic instant powder/capsule"},value:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด"},{label:{th:"กิมจิ",en:"Kimchi"},value:"กิมจิ"},{label:{th:"ชาหมัก",en:"Kombucha"},value:"ชาหมัก"},{label:{th:"โยเกิร์ต",en:"Yogurt"},value:"โยเกิร์ต"},{label:{th:"คีเฟอร์",en:"Kefir"},value:"คีเฟอร์"},{label:{th:"ผักดอง",en:"Pickles"},value:"ผักดอง"},{label:{th:"เทมเป",en:"Tempeh"},value:"เทมเป"},{label:{th:"นัตโตะ",en:"Nutto"},value:"นัตโตะ"},{label:{th:"อื่น ๆ โปรดระบุ ....",en:"others please specify ..."},value:"อื่น ๆ โปรดระบุ ...."}],answer:[],descriptionType:"info",description:null},q1_9:{question:{th:'โปรดระบุชื่ออาหารโปรไบโอติกส์ (กรณีที่ตอบ ""อื่น ๆ"" ในข้อ 1.8)',en:'Please specify probiotics that you take (Answer if you select "others" in 1.8)'},type:"tags",required:!1,choices:[],answer:[],descriptionType:"info",description:null},q1_10:{question:{th:'ท่านรับประทานอาหารโปรไบโอติกส์บ่อยเพียงใด (กรณีที่ตอบ ""ท่านรับประทานอาหารโปรไบโอติกส์"" ในข้อ 1.8)',en:"How often do you have probiotic food? (Answer if you take probiotics, e.g., Kimchi, Kombucha, Yogurt, etc. in 1.8)"},type:"radio",required:!1,choices:[{label:{th:"น้อยกว่า 1 ครั้งต่อสัปดาห์",en:"less than once per week"},value:"น้อยกว่า 1 ครั้งต่อสัปดาห์"},{label:{th:"1-2 ครั้งต่อสัปดาห์",en:"1-2 times per week"},value:"1-2 ครั้งต่อสัปดาห์"},{label:{th:"3-5 ครั้งต่อสัปดาห์",en:"3-5 times per week"},value:"3-5 ครั้งต่อสัปดาห์"},{label:{th:"6-7 ครั้งต่อสัปดาห์",en:"6-7 times per week"},value:"6-7 ครั้งต่อสัปดาห์"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q2_1:{question:{th:"ท่านนอนวันละกี่ชั่วโมงโดยเฉลี่ย",en:"How many hours a day do you sleep on average?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 ชั่วโมง",en:"less than 5 hours"},value:"น้อยกว่า 5 ชั่วโมง"},{label:{th:"5-6 ชั่วโมง",en:"5-6 hours"},value:"5-6 ชั่วโมง"},{label:{th:"6-7 ชั่วโมง",en:"6-7 hours"},value:"6-7 ชั่วโมง"},{label:{th:"7-8 ชั่วโมง",en:"7-8 hours"},value:"7-8 ชั่วโมง"},{label:{th:"มากกว่า 8 ชั่วโมง",en:"more than 8 hours"},value:"มากกว่า 8 ชั่วโมง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_2:{question:{th:"ท่านออกกำลังกายบ่อยแค่ไหน",en:"How often do you exercise?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย",en:"never"},value:"ไม่เคย"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_3:{question:{th:"ท่านรู้สึกเครียดหรือวิตกกังวลบ่อยเพียงใด",en:"How often do you feel stressed or anxious?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"}],answer:null,descriptionType:"info",description:null},q2_4:{question:{th:"ท่านสูบบุหรี่บ่อยเพียงใด",en:"How often do you smoke?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ เลิกไปแล้ว",en:"never or quitted"},value:"ไม่เคย หรือ เลิกไปแล้ว"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_5:{question:{th:"ท่านดื่มเครื่องดื่มที่มีแอลกอฮอล์เป็นส่วนผสมบ่อยเพียงใด",en:"How often do you drink alcoholic beverage?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q3_1:{question:{th:"ท่านมีอาการแพ้แลคโตส (Lactose) หรือไม่",en:"Are you lactose intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_2:{question:{th:"ท่านมีอาการแพ้กลูเตน (Gluten) หรือไม่",en:"Are you gluten intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_3:{question:{th:"ท่านกำลังตั้งครรภ์อยู่หรือไม่",en:"Are you getting pregnant?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_4:{question:{th:"ท่านเกิดโดยการผ่าคลอดหรือไม่",en:"Were you born by caesaraen section?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_5:{question:{th:"ในวัยแรกเกิด (0-6 เดือน) ท่านรับประทานอาหารประเภทใดเป็นหลัก",en:"What was your main food in your infant age (0-6 months)?"},type:"radio",required:!0,choices:[{label:{th:"น้ำนมแม่",en:"breast milk"},value:"น้ำนมแม่"},{label:{th:"อาหารสำหรับเด็กแรกเกิด/นมผง",en:"formulated milk"},value:"อาหารสำหรับเด็กแรกเกิด/นมผง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_6:{question:{th:"ท่านมีปัญหาเรื่องฟันผุ ปวดฟัน และเหงือกอักเสบบ่อยเพียงใด",en:"How often do you have tooth decay and gingivitis?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"ทุก 6 เดือน",en:"every 6 months"},value:"ทุก 6 เดือน"},{label:{th:"ทุก 1 ปี",en:"every year"},value:"ทุก 1 ปี"},{label:{th:"มากกว่า 1 ปี",en:"more than 1 year"},value:"มากกว่า 1 ปี"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_7:{question:{th:"ท่านรับประทานยาปฏิชีวนะ ครั้งล่าสุดเมื่อไหร่",en:"When was the last time you took antibiotics?"},type:"radio",required:!0,choices:[{label:{th:"ภายใน 1 เดือนที่ผ่านมา",en:"within a month"},value:"ภายใน 1 เดือนที่ผ่านมา"},{label:{th:"2-3 เดือน",en:"2-3 months ago"},value:"2-3 เดือน"},{label:{th:"4-6 เดือน",en:"4-6 months ago"},value:"4-6 เดือน"},{label:{th:"7 เดือน - 1 ปี",en:"7 months - 1 year ago"},value:"7 เดือน - 1 ปี"},{label:{th:"นานกว่า 1 ปี / ไม่เคย",en:"more than 1 year / never"},value:"นานกว่า 1 ปี / ไม่เคย"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"warning",description:{th:"คำเตือน: คุณรับประทานยาปฏิชีวนะ ภายใน 1 เดือนที่ผ่านมา ซึ่งอาจทำให้ความหลากหลายของจุลินทรีย์ลดลงและผลตรวจที่ได้ไม่สัมพันธ์กับภาวะปกติที่ควรจะเป็นของคุณ",en:"Warning: You took antibiotics within a month, which may reduce the diversity of bacteria and the result may not reflect your normal condition."}},q3_8:{question:{th:"ท่านถ่ายอุจจาระบ่อยเพียงใด",en:"How often do you poop?"},type:"radio",required:!0,choices:[{label:{th:"นานกว่า 2-3 วัน ครั้ง",en:"1 time in 2-3 days"},value:"นานกว่า 2-3 วัน ครั้ง"},{label:{th:"2-3 วันครั้ง",en:"2-3 days per time"},value:"2-3 วันครั้ง"},{label:{th:"ทุกวัน วันละ 1 ครั้ง",en:"once a day"},value:"ทุกวัน วันละ 1 ครั้ง"},{label:{th:"ทุกวัน มากกว่า 1 ครั้ง",en:"more than 1 times per day"},value:"ทุกวัน มากกว่า 1 ครั้ง"}],answer:null,descriptionType:"info",description:null},q3_9:{question:{th:"โดยปกติลักษณะอุจจาระของท่านเป็นแบบไหน",en:"What does your stool look like?"},type:"radio",required:!0,choices:[{label:{th:"อุจจาระมีลักษณะแยกกันเป็นก้อน ๆ คล้ายเมล็ดถั่ว (ชับถ่ายยาก)",en:"Seperate hard lumps"},image:"/images/stools/type_1.webp",value:"ประเภทที่ 1"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่เป็นก้อน พื้นผิวนูน ๆ ไม่เรียบ",en:"Lumpy and sausage like"},image:"/images/stools/type_2.webp",value:"ประเภทที่ 2"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่มีรอยแตกที่พื้นผิว",en:"A sausage shapre with cracks in the surface"},image:"/images/stools/type_3.webp",value:"ประเภทที่ 3"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก หรือ งู พื้นผิวเรียบและอ่อนนุ่ม",en:"Like a smooth, soft sausage or snake"},image:"/images/stools/type_4.webp",value:"ประเภทที่ 4"},{label:{th:"อุจจาระมีลักษณะเป็นก้อนนุ่ม แยกกันเป็นก้อน ๆ",en:"Soft blobs with clear-cut edges"},image:"/images/stools/type_5.webp",value:"ประเภทที่ 5"},{label:{th:"อุจจาระมีลักษณะอ่อน มีขอบหยัก หนาอ่อนนุ่ม",en:"Mushy consistency with ragged edges"},image:"/images/stools/type_6.webp",value:"ประเภทที่ 6"},{label:{th:"อุจจาระมีลักษณะเป็นน้ำ เหลว ไม่เป็นก้อน",en:"Liquid consistency with no solid pieces"},image:"/images/stools/type_7.webp",value:"ประเภทที่ 7"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}}];function Sn(){const e=T(),r=T($n),a=T({finish_p1:!1,finish_p2:!1,finish_p3:!1}),q=_(()=>{const o={};return r.value.forEach(f=>{for(const[s,c]of Object.entries(f))o[s]=c}),o});function b(o){const f={};return Object.entries(r.value[o]).forEach(([s,c])=>f[s]=c.answer),f}function u(o){Object.entries(q.value).forEach(([f,s])=>{const c=o[f],j=["tags","checkbox"].includes(s.type);s.answer=j&&c?c.split("|"):c})}async function m(o){const f={params:{hash_code:o}},s=await ue.get("/api/questionnaire/answer",f);return e.value=s.data.id,u(s.data),Object.entries(a.value).forEach(([c,j])=>{a.value[c]=s.data[c]}),s.data}return{id:e,questionnaires:r,listOfQuestions:q,finishState:a,getCurrentAnswersByPageIndex:b,getQuestionnaireAnswers:m}}const Cn=T([{title:"qtn.label.section_1",subtitle:"qtn.sub_label.section_1",icon:"fa-solid fa-id-card-clip",isLink:!0},{title:"qtn.label.section_2",subtitle:"qtn.sub_label.section_2",icon:"fa-solid fa-flask",isLink:!0},{title:"qtn.label.section_3",subtitle:"qtn.sub_label.section_3",icon:"fa-solid fa-file-import",isLink:!0}]),Ln={class:"tw-grid tw-grid-cols-1 xl:tw-grid-cols-3 tw-gap-6"},In={class:"xl:tw-order-last"},On={class:"tw-border tw-rounded-lg tw-py-6"},Pn={class:"tw-col-span-2"},An={class:"tw-flex tw-justify-between"},jn={class:"tw-text-center"},En={class:"tw-text-lg tw-font-medium tw-mb-3"},Bn={class:"tw-text-center"},Qn={class:"tw-text-lg tw-font-medium tw-mb-3"},Wn=W({__name:"Questionnaire",props:{customer:{type:Object,default:{...Re},required:!0},hashCode:{type:String,required:!0}},setup(e){const r=e,{t:a,locale:q}=oe(),b=De(),u=Me(),m=T({...Ue}),{id:o,listOfQuestions:f,questionnaires:s,finishState:c,getCurrentAnswersByPageIndex:j,getQuestionnaireAnswers:ve}=Sn(),{isLoading:me,setLoading:he}=se(),N=T(!1),z=T(!1),U=T(!0),fe=_(()=>{const n=s.value.findIndex(t=>Object.entries(t).filter(([i,l])=>O(l,i)).some(([i,l])=>{var h;return l.answer===null||!((h=l.answer)!=null&&h.length)}));return n===-1?1:n+1}),w=_(()=>parseInt(b.query.page)-1),F=_(()=>{let n=w.value,t=w.value+2;return n<1&&(n=null),t>s.value.length&&(t=null),{prev:n,next:t}}),be=_(()=>s.value[w.value]),$=_(()=>Object.values(c.value).every(n=>n));async function ye(){if(w.value===s.value.length-1)return N.value=!0;await X()&&(K(),u.push({query:{...b.query,page:F.value.next}}))}async function ge(){let n;$.value||(n=await X()),n&&(K(),u.push({query:{...b.query,page:1}}),z.value=!0)}function we(){u.push({name:"dashboard"})}function qe(n){u.push({query:{...b.query,page:n+1}})}async function _e(){try{await ve(r.hashCode),b.query.page||(b.meta.bypass=!0,u.replace({query:{...b.query,page:fe.value}})),ne()}catch{U.value=!1,m.value.severity="error",m.value.message=a("error.getQuestionnaire"),m.value.isShown=!0}finally{he(!1)}}_e();const{isLoading:Y,setLoading:G}=se(!1),{getResponseErrorMessage:ke}=Je(),xe=_(()=>Se()),Te=_(()=>$.value&&w.value!==s.value.length-1||!$.value),J=_(()=>w.value===s.value.length-1),$e=_(()=>{const n=Object.entries(f.value).filter(([i,l])=>!I(i)&&O(l,i)).length,t=Object.entries(f.value).filter(([i,l])=>{var h;return!I(i)&&O(l,i)&&(l.answer||((h=l.answer)==null?void 0:h.length))}).length;return $.value?100:Math.round(t/n*100)});function Se(n=void 0){var i;const t=s.value[n||n===0?n:w.value];for(const l in t){const h=t[l];if(O(h,l)&&(!h.answer||!((i=h.answer)!=null&&i.length)))return!1}return!0}async function X(){try{G(!0);const n={questionnaire_id:o.value,page:w.value+1,answers:j(w.value)};return await ue.put("/api/questionnaire/answer",n,We()),c.value[`finish_p${w.value+1}`]=!0,!0}catch(n){if(console.log(n),m.value.severity="error",n instanceof Xe){const t=ke(n);m.value.message=t.message}else m.value.message=a("error.unknown");m.value.isShown=!0,le()}finally{G(!1)}}const{setDirty:Ce,clearDirty:K}=Ze();Q(s.value,()=>$.value||Ce());function Le(){K(),u.push({query:{...b.query,page:F.value.prev}})}Q(w,()=>le());const Z=_(()=>({processes:Cn.value,currentIndex:parseInt(b.query.page)-1})),Ie=_(()=>s.value.map((t,i)=>Object.entries(t).filter(([h,k])=>O(k,h)).every(([h,k])=>{var B;return k.answer!==null&&((B=k.answer)==null?void 0:B.length)})?i:null).filter(t=>t!==null));function ee(n,t){return`${t.substring(1,t.length).replace("_",".")}. ${a("template",{th:n.th,en:n.en})}`}function Oe(n){return n.map(t=>({label:a("template",{th:t.label.th,en:t.label.en}),value:t.value,superscript:q.value==="en"?t.superscript:void 0,image:t.image}))}const E=T("");function Pe(n){const t=n.target,l=s.value[w.value][t.id].answer;E.value&&!l.includes(E.value)&&l.push(E.value),E.value=""}function Ae(n,t,i){const l=s.value[w.value][i];l.answer&&l.answer.splice(t,1)}function I(n){var i,l;if(!U.value||$.value)return!0;const t=s.value[0].q1_8;switch(n){case"q1_9":const h=t.choices[t.choices.length-1].value;return!((i=t.answer)!=null&&i.includes(h));case"q1_10":return!((l=t.answer)!=null&&l.length);case"q3_3":return r.customer.gender==="male";default:return!1}}function O(n,t){switch(t){case"q1_9":case"q1_10":return!I(t);default:return n.required}}function je(n){switch(n){case"q1_1":return q.value==="en";case"q3_7":return s.value[2].q3_7.answer==="ภายใน 1 เดือนที่ผ่านมา"}}function ne(){const n=s.value[2].q3_3;r.customer.gender==="male"&&(n.answer="ไม่ใช่")}return Q(r.customer,()=>ne()),Q(s.value[0].q1_8,n=>{var h,k;const t=s.value[0].q1_9,i=n.choices[n.choices.length-1].value;(h=n.answer)!=null&&h.includes(i)||(t.answer=[]);const l=s.value[0].q1_10;(k=n.answer)!=null&&k.length||(l.answer="")}),(n,t)=>(d(),g("div",null,[S(Ge,{title:v(a)("title.questionnaire"),bordered:""},{headerRight:C(()=>[$.value?(d(),P(v(pe),{key:0,severity:"success",class:"tw-capitalize"},{default:C(()=>[V(x(v(a)("success.completedQuestionnaire")),1)]),_:1})):L("",!0)]),default:C(()=>[v(me)?(d(),P(Ye,{key:0})):(d(),g(R,{key:1},[m.value.isShown?(d(),P(v(Ee),{key:0,severity:m.value.severity,closable:!1},{default:C(()=>[V(x(m.value.message),1)]),_:1},8,["severity"])):L("",!0),S(Tn,{value:$e.value},null,8,["value"]),p("div",Ln,[p("div",In,[p("div",On,[S(bn,{events:Z.value.processes,passedEvents:Ie.value,currentIndex:Z.value.currentIndex,onClick:qe},null,8,["events","passedEvents","currentIndex"])])]),p("div",Pn,[(d(!0),g(R,null,re(be.value,(i,l)=>{var h,k;return d(),g("div",{class:H([{"tw-rounded-lg tw-py-3 tw-cursor-not-allowed":I(l),"tw-bg-slate-100 tw-opacity-30":I(l)&&!$.value},"tw-px-3 tw-my-3"])},[i.type==="tags"?(d(),P(ae,{key:0,modelValue:E.value,"onUpdate:modelValue":t[0]||(t[0]=B=>E.value=B),type:"tags",id:l,label:ee(i.question,l),required:O(i,l),tags:i.answer||[],onOnPressEnter:Pe,onOnTagRemove:Ae,disabled:I(l),class:"tw-mb-6"},null,8,["modelValue","id","label","required","tags","disabled"])):(d(),P(ae,{key:1,modelValue:i.answer,"onUpdate:modelValue":B=>i.answer=B,type:i.type,id:l,label:ee(i.question,l),options:Oe(i.choices),required:O(i,l),disabled:I(l),class:"tw-mb-6"},null,8,["modelValue","onUpdate:modelValue","type","id","label","options","required","disabled"])),je(l)?(d(),g("div",{key:2,class:H([{"tw-text-slate-500":i.descriptionType==="info","tw-text-rose-500 tw-border-rose-500":i.descriptionType==="warning"},"tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"])},x(v(a)("template",{th:(h=i.description)==null?void 0:h.th,en:(k=i.description)==null?void 0:k.en})),3)):L("",!0)],2)}),256))])]),p("div",An,[S(te,{rounded:"",id:"previous-qtn-page",label:v(a)("common.previous"),icon:"fa-solid fa-chevron-left",onClick:Le,disabled:F.value.prev===null,buttonType:"leftSlash",class:"c-btn-slate"},null,8,["label","disabled"]),Te.value?(d(),P(te,{key:0,rounded:"",id:"next-qtn-page",label:J.value?v(a)("action.submitQuestionnaire"):v(a)("common.next"),icon:J.value?"fa-solid fa-check":"fa-solid fa-chevron-right",onClick:ye,disabled:!xe.value||v(Y),isLoading:v(Y),buttonType:"rightSlash",class:"c-btn-pri"},null,8,["label","icon","disabled","isLoading"])):L("",!0)])],64))]),_:1},8,["title"]),S(ie,{visible:N.value,"onUpdate:visible":t[1]||(t[1]=i=>N.value=i),onConfirm:ge,type:"warning",yesLabel:v(a)("common.submit"),noLabel:v(a)("common.cancel")},{default:C(()=>[p("div",jn,[p("div",En,x(v(a)("instruction.confirmSubmitQuestionnaire[0]")),1),p("div",null,x(v(a)("instruction.confirmSubmitQuestionnaire[1]")),1)])]),_:1},8,["visible","yesLabel","noLabel"]),S(ie,{visible:z.value,"onUpdate:visible":t[2]||(t[2]=i=>z.value=i),type:"success",onClose:we,noLabel:v(a)("common.leavePage"),onlyClose:""},{default:C(()=>[p("div",Bn,[p("div",Qn,x(v(a)("success.successSubmitQuestionnaire")),1)])]),_:1},8,["visible","noLabel"])]))}});export{Wn as _,ce as s};
//# sourceMappingURL=Questionnaire.vue_vue_type_script_setup_true_lang-90063859.js.map
