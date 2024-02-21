import{s as Be}from"./message.esm-14a5a676.js";import{N as R,ai as Ee,T as D,o as d,c as y,F as M,h as re,O as b,b as p,H as A,A as C,b3 as Qe,aV as Ve,b4 as He,b5 as Ne,y as j,V as ze,k as V,d as W,u as oe,x as $,B as S,n as H,L as Fe,W as Ke,t as x,e as c,s as L,q,i as ue,a8 as Me,m as Re,p as De,w as Q,a1 as We,a5 as te,_ as ae}from"./index-6e0940f3.js";import{_ as Ue}from"./LoadingScreen.vue_vue_type_script_setup_true_lang-c909f977.js";import{_ as Ye}from"./Container.vue_vue_type_script_setup_true_lang-8561ee72.js";import{_ as ie}from"./Dialog.vue_vue_type_script_setup_true_lang-99e590b8.js";import{u as Ge,A as Je}from"./error-f135e45d.js";import{u as Xe}from"./displayMessage-5bd61630.js";import{s as le}from"./screen-33eb472b.js";import{u as se}from"./loading-59e552cb.js";import{u as Ze}from"./dirty-519bb33a.js";var en=`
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
`,nn={root:function(o){var a=o.props;return["p-timeline p-component","p-timeline-"+a.align,"p-timeline-"+a.layout]},event:"p-timeline-event",opposite:"p-timeline-event-opposite",separator:"p-timeline-event-separator",marker:"p-timeline-event-marker",connector:"p-timeline-event-connector",content:"p-timeline-event-content"},tn=R.extend({name:"timeline",css:en,classes:nn}),an={name:"BaseTimeline",extends:D,props:{value:null,align:{mode:String,default:"left"},layout:{mode:String,default:"vertical"},dataKey:null},style:tn,provide:function(){return{$parentInstance:this}}},ce={name:"Timeline",extends:an,methods:{getKey:function(o,a){return this.dataKey?Ee.resolveFieldData(o,this.dataKey):a},getPTOptions:function(o,a){return this.ptm(o,{context:{index:a,count:this.value.length}})}}};function ln(e,o,a,w,h,u){return d(),y("div",b({class:e.cx("root")},e.ptm("root"),{"data-pc-name":"timeline"}),[(d(!0),y(M,null,re(e.value,function(_,r){return d(),y("div",b({key:u.getKey(_,r),class:e.cx("event")},u.getPTOptions("event",r)),[p("div",b({class:e.cx("opposite",{index:r})},u.getPTOptions("opposite",r)),[A(e.$slots,"opposite",{item:_,index:r})],16),p("div",b({class:e.cx("separator")},u.getPTOptions("separator",r)),[A(e.$slots,"marker",{item:_,index:r},function(){return[p("div",b({class:e.cx("marker")},u.getPTOptions("marker",r)),null,16)]}),r!==e.value.length-1?A(e.$slots,"connector",{key:0,item:_,index:r},function(){return[p("div",b({class:e.cx("connector")},u.getPTOptions("connector",r)),null,16)]}):C("",!0)],16),p("div",b({class:e.cx("content")},u.getPTOptions("content",r)),[A(e.$slots,"content",{item:_,index:r})],16)],16)}),128))],16)}ce.render=ln;var sn=`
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
`,rn={root:function(o){var a=o.props,w=o.instance;return["p-inline-message p-component p-inline-message-"+a.severity,{"p-inline-message-icon-only":!w.$slots.default}]},icon:function(o){var a=o.props;return["p-inline-message-icon",a.icon]},text:"p-inline-message-text"},on=R.extend({name:"inlinemessage",css:sn,classes:rn}),un={name:"BaseInlineMessage",extends:D,props:{severity:{type:String,default:"error"},icon:{type:String,default:void 0}},style:on,provide:function(){return{$parentInstance:this}}},pe={name:"InlineMessage",extends:un,timeout:null,data:function(){return{visible:!0}},mounted:function(){var o=this;this.sticky||setTimeout(function(){o.visible=!1},this.life)},computed:{iconComponent:function(){return{info:Qe,success:Ve,warn:He,error:Ne}[this.severity]}}};function cn(e,o,a,w,h,u){return d(),y("div",b({role:"alert","aria-live":"assertive","aria-atomic":"true",class:e.cx("root")},e.ptm("root")),[A(e.$slots,"icon",{},function(){return[(d(),j(ze(e.icon?"span":u.iconComponent),b({class:e.cx("icon")},e.ptm("icon")),null,16,["class"]))]}),p("span",b({class:e.cx("text")},e.ptm("text")),[A(e.$slots,"default",{},function(){return[V(" ")]})],16)],16)}pe.render=cn;const pn={class:"tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center"},dn=["onClick"],mn=p("i",{class:"fa-solid fa-check"},null,-1),vn=[mn],hn=["onClick"],fn={class:"tw-text-slate-500 tw-text-xs"},bn=W({__name:"VerticalTimeline",props:{events:{type:Array,required:!0},passedEvents:{type:Array,default:[]},currentIndex:{type:Number,default:-1}},emits:["click"],setup(e,{emit:o}){const a=e,w=o,{t:h}=oe();function u(v){return a.passedEvents.includes(v)}function _(v){return a.currentIndex===v}function r(v){a.events[v].isLink&&w("click",v)}return(v,f)=>(d(),y("div",null,[$(c(ce),{value:e.events,class:"w-full"},{marker:S(l=>[p("div",pn,[p("div",{onClick:O=>r(l.index),class:H([{"tw-border-emerald-700 tw-animate-pulse":_(l.index),"tw-bg-emerald-500 tw-border-emerald-500 tw-text-white":u(l.index),"tw-bg-slate-200":!u(l.index),"tw-cursor-pointer":l.item.isLink},"sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"])},[Fe(p("span",null,vn,512),[[Ke,u(l.index)]])],10,dn)])]),content:S(l=>[p("span",{onClick:O=>r(l.index),class:H({"tw-cursor-pointer tw-underline":l.item.isLink})},x(c(h)(l.item.title)||" "),11,hn),p("div",fn,x(c(h)(l.item.subtitle)||" "),1)]),_:1},8,["value"])]))}});var yn=`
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
`,gn={root:function(o){var a=o.instance;return["p-progressbar p-component",{"p-progressbar-determinate":a.determinate,"p-progressbar-indeterminate":a.indeterminate}]},container:"p-progressbar-indeterminate-container",value:"p-progressbar-value p-progressbar-value-animate",label:"p-progressbar-label"},wn=R.extend({name:"progressbar",css:yn,classes:gn}),qn={name:"BaseProgressBar",extends:D,props:{value:{type:Number,default:null},mode:{type:String,default:"determinate"},showValue:{type:Boolean,default:!0}},style:wn,provide:function(){return{$parentInstance:this}}},de={name:"ProgressBar",extends:qn,computed:{progressStyle:function(){return{width:this.value+"%",display:"flex"}},indeterminate:function(){return this.mode==="indeterminate"},determinate:function(){return this.mode==="determinate"}}},_n=["aria-valuenow"];function kn(e,o,a,w,h,u){return d(),y("div",b({role:"progressbar",class:e.cx("root"),"aria-valuemin":"0","aria-valuenow":e.value,"aria-valuemax":"100"},e.ptm("root")),[u.determinate?(d(),y("div",b({key:0,class:e.cx("value"),style:u.progressStyle},e.ptm("value")),[e.value!=null&&e.value!==0&&e.showValue?(d(),y("div",b({key:0,class:e.cx("label")},e.ptm("label")),[A(e.$slots,"default",{},function(){return[V(x(e.value+"%"),1)]})],16)):C("",!0)],16)):C("",!0),u.indeterminate?(d(),y("div",b({key:1,class:e.cx("container")},e.ptm("container")),[p("div",b({class:e.cx("value")},e.ptm("value")),null,16)],16)):C("",!0)],16,_n)}de.render=kn;const xn={class:"tw-my-6"},Tn=W({__name:"ProgressBar",props:{value:{type:Number,default:-1}},setup(e){return(o,a)=>(d(),y("div",xn,[$(c(de),{value:e.value},null,8,["value"])]))}}),$n=[{q1_1:{question:{th:"ท่านเลือกรับประทานอาหารประเภทใดเป็นหลัก (เลือกตอบได้เพียง 1 ข้อ)",en:"What is your main food? (select only 1 choice)"},type:"radio",required:!0,choices:[{label:{th:"ผักและผลไม้",en:"vegetables and fruits"},value:"ผักและผลไม้"},{label:{th:"เนื้อสัตว์",en:"meat"},value:"เนื้อสัตว์"},{label:{th:"อาหารทะเล",en:"seafood"},value:"อาหารทะเล"},{label:{th:"อาหารเจ",en:"strict vegetarian food (j-food)"},value:"อาหารเจ",superscript:!0},{label:{th:"อาหารมังสวิรัติ",en:"vegetarian food"},value:"อาหารมังสวิรัติ"},{label:{th:"อาหารประเภทแป้ง (เช่น ข้าว ก๋วยเตี๋ยว และขนมปัง)",en:"carbohydrates (e.g. rice, noodle, and bread)"},value:"อาหารประเภทแป้ง"},{label:{th:"อาหารคีโต (คือ ลดคาร์โบไฮเดรตลงเหลือไม่เกิน 50 กรัมต่อวัน และเพิ่มปริมาณโปรตีนและไขมัน)",en:"keto food"},value:"อาหารคีโต"}],answer:null,descriptionType:"info",description:{th:"",en:"(1) vegetarian food (j-food): abtrain from the comsumption of animal-related diet and vegetables that have a strong flavor, such as garlic, red onions, green onions, chinese chives and parsley."}},q1_2:{question:{th:"ท่านรับประทานอาหารที่มีส่วนผสมของ นม เนย และชีส บ่อยเพียงใด เช่น ไอศครีม คุกกี้ ขนมปังบิสกิต ขนมปังกรอบ",en:"How often do you have food containing cow milk, butter, and cheese? (e.g., ice cream, cookies, biscuits, crackers)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_3:{question:{th:"ท่านรับประทานขนมขบเคี้ยวบ่อยเพียงใด",en:"How often do you have snacks?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_4:{question:{th:"ท่านรับประทานของหวานบ่อยเพียงใด เช่น ขนมไทย ลูกอม",en:"How often do you have sweets (e.g., Thai dessert, candy)?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_5:{question:{th:"ท่านรับประทานอาหารสำเร็จรูปและเนื้อสัตว์แปรรูปบ่อยเพียงใด เช่น บะหมี่กึ่งสำเร็จรูป ไส้กรอก กุนเชียง หมูยอ ปูอัด ลูกชิ้น",en:"How often do you have instant food and processed meat? (e.g., instant noodle, sausage, Chinese fat sausage, Vietnamese sausage, crab stick, meat ball)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_6:{question:{th:"ในแต่ละวัน ท่านดื่มน้ำมากแค่ไหน",en:"How much water do you drink in a day?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 แก้ว",en:"less than 5 glasses"},value:"น้อยกว่า 5 แก้ว"},{label:{th:"ประมาณ 5 แก้ว",en:"about 5 glasses"},value:"ประมาณ 5 แก้ว"},{label:{th:"ประมาณ 6 แก้ว",en:"about 6 glasses"},value:"ประมาณ 6 แก้ว"},{label:{th:"ประมาณ 8 แก้ว",en:"about 8 glasses"},value:"ประมาณ 8 แก้ว"},{label:{th:"มากกว่า 8 แก้ว",en:"more than 8 glasses"},value:"มากกว่า 8 แก้ว"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_7:{question:{th:"ท่านดื่มเครื่องดื่มที่มีน้ำตาลเป็นส่วนผสมบ่อยเพียงใด เช่น น้ำอัดลม น้ำผลไม้ ชานมไข่มุก กาแฟเย็น ชาเย็น",en:"How often do you have sugary drinks? (e.g., soft drink, juice, bubble milk tea, iced coffee, iced tea)"},type:"radio",required:!0,choices:[{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_8:{question:{th:"ท่านรับประทานอาหารโปรไบโอติกส์ประเภทใดบ้าง (กรุณาข้ามข้อนี้ไป หากท่านไม่ได้รับประทาน)",en:"What kind of probiotics do you take? (Skip this question if you do not take)"},type:"checkbox",required:!1,choices:[{label:{th:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด",en:"Probiotic instant powder/capsule"},value:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด"},{label:{th:"กิมจิ",en:"Kimchi"},value:"กิมจิ"},{label:{th:"ชาหมัก",en:"Kombucha"},value:"ชาหมัก"},{label:{th:"โยเกิร์ต",en:"Yogurt"},value:"โยเกิร์ต"},{label:{th:"คีเฟอร์",en:"Kefir"},value:"คีเฟอร์"},{label:{th:"ผักดอง",en:"Pickles"},value:"ผักดอง"},{label:{th:"เทมเป",en:"Tempeh"},value:"เทมเป"},{label:{th:"นัตโตะ",en:"Nutto"},value:"นัตโตะ"},{label:{th:"อื่น ๆ โปรดระบุ ....",en:"others please specify ..."},value:"อื่น ๆ โปรดระบุ ...."}],answer:[],descriptionType:"info",description:null},q1_9:{question:{th:'โปรดระบุชื่ออาหารโปรไบโอติกส์ (กรณีที่ตอบ ""อื่น ๆ"" ในข้อ 1.8)',en:'Please specify probiotics that you take (Answer if you select "others" in 1.8)'},type:"tags",required:!1,choices:[],answer:[],descriptionType:"info",description:null},q1_10:{question:{th:'ท่านรับประทานอาหารโปรไบโอติกส์บ่อยเพียงใด (กรณีที่ตอบ ""ท่านรับประทานอาหารโปรไบโอติกส์"" ในข้อ 1.8)',en:"How often do you have probiotic food? (Answer if you take probiotics, e.g., Kimchi, Kombucha, Yogurt, etc. in 1.8)"},type:"radio",required:!1,choices:[{label:{th:"น้อยกว่า 1 ครั้งต่อสัปดาห์",en:"less than once per week"},value:"น้อยกว่า 1 ครั้งต่อสัปดาห์"},{label:{th:"1-2 ครั้งต่อสัปดาห์",en:"1-2 times per week"},value:"1-2 ครั้งต่อสัปดาห์"},{label:{th:"3-5 ครั้งต่อสัปดาห์",en:"3-5 times per week"},value:"3-5 ครั้งต่อสัปดาห์"},{label:{th:"6-7 ครั้งต่อสัปดาห์",en:"6-7 times per week"},value:"6-7 ครั้งต่อสัปดาห์"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q2_1:{question:{th:"ท่านนอนวันละกี่ชั่วโมงโดยเฉลี่ย",en:"How many hours a day do you sleep on average?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 ชั่วโมง",en:"less than 5 hours"},value:"น้อยกว่า 5 ชั่วโมง"},{label:{th:"5-6 ชั่วโมง",en:"5-6 hours"},value:"5-6 ชั่วโมง"},{label:{th:"6-7 ชั่วโมง",en:"6-7 hours"},value:"6-7 ชั่วโมง"},{label:{th:"7-8 ชั่วโมง",en:"7-8 hours"},value:"7-8 ชั่วโมง"},{label:{th:"มากกว่า 8 ชั่วโมง",en:"more than 8 hours"},value:"มากกว่า 8 ชั่วโมง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_2:{question:{th:"ท่านออกกำลังกายบ่อยแค่ไหน",en:"How often do you exercise?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย",en:"never"},value:"ไม่เคย"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_3:{question:{th:"ท่านรู้สึกเครียดหรือวิตกกังวลบ่อยเพียงใด",en:"How often do you feel stressed or anxious?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"}],answer:null,descriptionType:"info",description:null},q2_4:{question:{th:"ท่านสูบบุหรี่บ่อยเพียงใด",en:"How often do you smoke?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ เลิกไปแล้ว",en:"never or quitted"},value:"ไม่เคย หรือ เลิกไปแล้ว"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_5:{question:{th:"ท่านดื่มเครื่องดื่มที่มีแอลกอฮอล์เป็นส่วนผสมบ่อยเพียงใด",en:"How often do you drink alcoholic beverage?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q3_1:{question:{th:"ท่านมีอาการแพ้แลคโตส (Lactose) หรือไม่",en:"Are you lactose intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_2:{question:{th:"ท่านมีอาการแพ้กลูเตน (Gluten) หรือไม่",en:"Are you gluten intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_3:{question:{th:"ท่านกำลังตั้งครรภ์อยู่หรือไม่",en:"Are you getting pregnant?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_4:{question:{th:"ท่านเกิดโดยการผ่าคลอดหรือไม่",en:"Were you born by caesaraen section?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_5:{question:{th:"ในวัยแรกเกิด (0-6 เดือน) ท่านรับประทานอาหารประเภทใดเป็นหลัก",en:"What was your main food in your infant age (0-6 months)?"},type:"radio",required:!0,choices:[{label:{th:"น้ำนมแม่",en:"breast milk"},value:"น้ำนมแม่"},{label:{th:"อาหารสำหรับเด็กแรกเกิด/นมผง",en:"formulated milk"},value:"อาหารสำหรับเด็กแรกเกิด/นมผง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_6:{question:{th:"ท่านมีปัญหาเรื่องฟันผุ ปวดฟัน และเหงือกอักเสบบ่อยเพียงใด",en:"How often do you have tooth decay and gingivitis?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"ทุก 6 เดือน",en:"every 6 months"},value:"ทุก 6 เดือน"},{label:{th:"ทุก 1 ปี",en:"every year"},value:"ทุก 1 ปี"},{label:{th:"มากกว่า 1 ปี",en:"more than 1 year"},value:"มากกว่า 1 ปี"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_7:{question:{th:"ท่านรับประทานยาปฏิชีวนะ ครั้งล่าสุดเมื่อไหร่",en:"When was the last time you took antibiotics?"},type:"radio",required:!0,choices:[{label:{th:"ภายใน 1 เดือนที่ผ่านมา",en:"within a month"},value:"ภายใน 1 เดือนที่ผ่านมา"},{label:{th:"2-3 เดือน",en:"2-3 months ago"},value:"2-3 เดือน"},{label:{th:"4-6 เดือน",en:"4-6 months ago"},value:"4-6 เดือน"},{label:{th:"7 เดือน - 1 ปี",en:"7 months - 1 year ago"},value:"7 เดือน - 1 ปี"},{label:{th:"นานกว่า 1 ปี / ไม่เคย",en:"more than 1 year / never"},value:"นานกว่า 1 ปี / ไม่เคย"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"warning",description:{th:"คำเตือน: คุณรับประทานยาปฏิชีวนะ ภายใน 1 เดือนที่ผ่านมา ซึ่งอาจทำให้ความหลากหลายของจุลินทรีย์ลดลงและผลตรวจที่ได้ไม่สัมพันธ์กับภาวะปกติที่ควรจะเป็นของคุณ",en:"Warning: You took antibiotics within a month, which may reduce the diversity of bacteria and the result may not reflect your normal condition."}},q3_8:{question:{th:"ท่านถ่ายอุจจาระบ่อยเพียงใด",en:"How often do you poop?"},type:"radio",required:!0,choices:[{label:{th:"นานกว่า 2-3 วัน ครั้ง",en:"1 time in 2-3 days"},value:"นานกว่า 2-3 วัน ครั้ง"},{label:{th:"2-3 วันครั้ง",en:"2-3 days per time"},value:"2-3 วันครั้ง"},{label:{th:"ทุกวัน วันละ 1 ครั้ง",en:"once a day"},value:"ทุกวัน วันละ 1 ครั้ง"},{label:{th:"ทุกวัน มากกว่า 1 ครั้ง",en:"more than 1 times per day"},value:"ทุกวัน มากกว่า 1 ครั้ง"}],answer:null,descriptionType:"info",description:null},q3_9:{question:{th:"โดยปกติลักษณะอุจจาระของท่านเป็นแบบไหน",en:"What does your stool look like?"},type:"radio",required:!0,choices:[{label:{th:"อุจจาระมีลักษณะแยกกันเป็นก้อน ๆ คล้ายเมล็ดถั่ว (ชับถ่ายยาก)",en:"Seperate hard lumps"},image:"/images/stools/type_1.webp",value:"ประเภทที่ 1"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่เป็นก้อน พื้นผิวนูน ๆ ไม่เรียบ",en:"Lumpy and sausage like"},image:"/images/stools/type_2.webp",value:"ประเภทที่ 2"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่มีรอยแตกที่พื้นผิว",en:"A sausage shapre with cracks in the surface"},image:"/images/stools/type_3.webp",value:"ประเภทที่ 3"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก หรือ งู พื้นผิวเรียบและอ่อนนุ่ม",en:"Like a smooth, soft sausage or snake"},image:"/images/stools/type_4.webp",value:"ประเภทที่ 4"},{label:{th:"อุจจาระมีลักษณะเป็นก้อนนุ่ม แยกกันเป็นก้อน ๆ",en:"Soft blobs with clear-cut edges"},image:"/images/stools/type_5.webp",value:"ประเภทที่ 5"},{label:{th:"อุจจาระมีลักษณะอ่อน มีขอบหยัก หนาอ่อนนุ่ม",en:"Mushy consistency with ragged edges"},image:"/images/stools/type_6.webp",value:"ประเภทที่ 6"},{label:{th:"อุจจาระมีลักษณะเป็นน้ำ เหลว ไม่เป็นก้อน",en:"Liquid consistency with no solid pieces"},image:"/images/stools/type_7.webp",value:"ประเภทที่ 7"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}}];function Sn(){const e=L(),o=L($n),a=L({finish_p1:!1,finish_p2:!1,finish_p3:!1}),w=q(()=>{const r={};return o.value.forEach(v=>{for(const[f,l]of Object.entries(v))r[f]=l}),r});function h(r){const v={};return Object.entries(o.value[r]).forEach(([f,l])=>v[f]=l.answer),v}function u(r){Object.entries(w.value).forEach(([v,f])=>{const l=r[v],O=["tags","checkbox"].includes(f.type);f.answer=O&&l?l.split("|"):l})}async function _(r){const v={params:{hash_code:r}},f=await ue.get("/api/questionnaire/answer",v);return e.value=f.data.id,u(f.data),Object.entries(a.value).forEach(([l,O])=>{a.value[l]=f.data[l]}),f.data}return{id:e,questionnaires:o,listOfQuestions:w,finishState:a,getCurrentAnswersByPageIndex:h,getQuestionnaireAnswers:_}}const Cn=L([{title:"qtn.label.section_1",subtitle:"qtn.sub_label.section_1",icon:"fa-solid fa-id-card-clip",isLink:!0},{title:"qtn.label.section_2",subtitle:"qtn.sub_label.section_2",icon:"fa-solid fa-flask",isLink:!0},{title:"qtn.label.section_3",subtitle:"qtn.sub_label.section_3",icon:"fa-solid fa-file-import",isLink:!0}]),Ln={class:"tw-grid tw-grid-cols-1 xl:tw-grid-cols-3 tw-gap-6"},On={class:"xl:tw-order-last"},In={class:"tw-border tw-rounded-lg tw-py-6"},Pn={class:"tw-col-span-2"},jn={class:"tw-flex tw-justify-between"},An={class:"tw-text-center"},Bn={class:"tw-text-lg tw-font-medium tw-mb-3"},En={class:"tw-text-center"},Qn={class:"tw-text-lg tw-font-medium tw-mb-3"},Un=W({__name:"Questionnaire",props:{customer:{type:Object,default:{...Me},required:!0},hashCode:{type:String,required:!0}},setup(e){const o=e,{t:a,locale:w}=oe(),h=Re(),u=De(),{getResponseErrorMessage:_}=Ge(),{displayMessage:r}=Xe(),{id:v,listOfQuestions:f,questionnaires:l,finishState:O,getCurrentAnswersByPageIndex:me,getQuestionnaireAnswers:ve}=Sn(),{isLoading:he,setLoading:fe}=se(),N=L(!1),z=L(!1),U=L(!0),be=q(()=>{const n=l.value.findIndex(t=>Object.entries(t).filter(([i,s])=>P(s,i)).some(([i,s])=>{var m;return s.answer===null||!((m=s.answer)!=null&&m.length)}));return n===-1?1:n+1}),g=q(()=>parseInt(h.query.page)-1),F=q(()=>{let n=g.value,t=g.value+2;return n<1&&(n=null),t>l.value.length&&(t=null),{prev:n,next:t}}),ye=q(()=>l.value[g.value]),T=q(()=>Object.values(O.value).every(n=>n));async function ge(){if(g.value===l.value.length-1)return N.value=!0;await X()&&(K(),u.push({query:{...h.query,page:F.value.next}}))}async function we(){let n;T.value||(n=await X()),n&&(K(),u.push({query:{...h.query,page:1}}),z.value=!0)}function qe(){u.push({name:"dashboard"})}function _e(n){u.push({query:{...h.query,page:n+1}})}async function ke(){try{await ve(o.hashCode),h.query.page||(h.meta.bypass=!0,u.replace({query:{...h.query,page:be.value}})),ne()}catch{U.value=!1,r.value.severity="error",r.value.message=a("error.getQuestionnaire"),r.value.isShown=!0}finally{fe(!1)}}ke();const{isLoading:Y,setLoading:G}=se(!1),xe=q(()=>Se()),Te=q(()=>T.value&&g.value!==l.value.length-1||!T.value),J=q(()=>g.value===l.value.length-1),$e=q(()=>{const n=Object.entries(f.value).filter(([i,s])=>!I(i)&&P(s,i)).length,t=Object.entries(f.value).filter(([i,s])=>{var m;return!I(i)&&P(s,i)&&(s.answer||((m=s.answer)==null?void 0:m.length))}).length;return T.value?100:Math.round(t/n*100)});function Se(n=void 0){var i;const t=l.value[n||n===0?n:g.value];for(const s in t){const m=t[s];if(P(m,s)&&(!m.answer||!((i=m.answer)!=null&&i.length)))return!1}return!0}async function X(){try{G(!0);const n={questionnaire_id:v.value,page:g.value+1,answers:me(g.value)};return await ue.put("/api/questionnaire/answer",n,We()),O.value[`finish_p${g.value+1}`]=!0,!0}catch(n){if(console.log(n),r.value.severity="error",n instanceof Je){const t=_(n);r.value.message=t.message}else r.value.message=a("error.unknown");r.value.isShown=!0,le()}finally{G(!1)}}const{setDirty:Ce,clearDirty:K}=Ze();Q(l.value,()=>T.value||Ce());function Le(){K(),u.push({query:{...h.query,page:F.value.prev}})}Q(g,()=>le());const Z=q(()=>({processes:Cn.value,currentIndex:parseInt(h.query.page)-1})),Oe=q(()=>l.value.map((t,i)=>Object.entries(t).filter(([m,k])=>P(k,m)).every(([m,k])=>{var E;return k.answer!==null&&((E=k.answer)==null?void 0:E.length)})?i:null).filter(t=>t!==null));function ee(n,t){return`${t.substring(1,t.length).replace("_",".")}. ${a("template",{th:n.th,en:n.en})}`}function Ie(n){return n.map(t=>({label:a("template",{th:t.label.th,en:t.label.en}),value:t.value,superscript:w.value==="en"?t.superscript:void 0,image:t.image}))}const B=L("");function Pe(n){const t=n.target,s=l.value[g.value][t.id].answer;B.value&&!s.includes(B.value)&&s.push(B.value),B.value=""}function je(n,t,i){const s=l.value[g.value][i];s.answer&&s.answer.splice(t,1)}function I(n){var i,s;if(!U.value||T.value)return!0;const t=l.value[0].q1_8;switch(n){case"q1_9":const m=t.choices[t.choices.length-1].value;return!((i=t.answer)!=null&&i.includes(m));case"q1_10":return!((s=t.answer)!=null&&s.length);case"q3_3":return o.customer.gender==="male";default:return!1}}function P(n,t){switch(t){case"q1_9":case"q1_10":return!I(t);default:return n.required}}function Ae(n){switch(n){case"q1_1":return w.value==="en";case"q3_7":return l.value[2].q3_7.answer==="ภายใน 1 เดือนที่ผ่านมา"}}function ne(){const n=l.value[2].q3_3;o.customer.gender==="male"&&(n.answer="ไม่ใช่")}return Q(o.customer,()=>ne()),Q(l.value[0].q1_8,n=>{var m,k;const t=l.value[0].q1_9,i=n.choices[n.choices.length-1].value;(m=n.answer)!=null&&m.includes(i)||(t.answer=[]);const s=l.value[0].q1_10;(k=n.answer)!=null&&k.length||(s.answer="")}),(n,t)=>(d(),y("div",null,[$(Ye,{title:c(a)("title.questionnaire"),bordered:""},{headerRight:S(()=>[T.value?(d(),j(c(pe),{key:0,severity:"success",class:"tw-capitalize"},{default:S(()=>[V(x(c(a)("success.completedQuestionnaire")),1)]),_:1})):C("",!0)]),default:S(()=>[c(he)?(d(),j(Ue,{key:0})):(d(),y(M,{key:1},[c(r).isShown?(d(),j(c(Be),{key:0,severity:c(r).severity,closable:!1},{default:S(()=>[V(x(c(r).message),1)]),_:1},8,["severity"])):C("",!0),$(Tn,{value:$e.value},null,8,["value"]),p("div",Ln,[p("div",On,[p("div",In,[$(bn,{events:Z.value.processes,passedEvents:Oe.value,currentIndex:Z.value.currentIndex,onClick:_e},null,8,["events","passedEvents","currentIndex"])])]),p("div",Pn,[(d(!0),y(M,null,re(ye.value,(i,s)=>{var m,k;return d(),y("div",{class:H([{"tw-rounded-lg tw-py-3 tw-cursor-not-allowed":I(s),"tw-bg-slate-100 tw-opacity-30":I(s)&&!T.value},"tw-px-3 tw-my-3"])},[i.type==="tags"?(d(),j(ae,{key:0,modelValue:B.value,"onUpdate:modelValue":t[0]||(t[0]=E=>B.value=E),type:"tags",id:s,label:ee(i.question,s),required:P(i,s),tags:i.answer||[],onOnPressEnter:Pe,onOnTagRemove:je,disabled:I(s),class:"tw-mb-6"},null,8,["modelValue","id","label","required","tags","disabled"])):(d(),j(ae,{key:1,modelValue:i.answer,"onUpdate:modelValue":E=>i.answer=E,type:i.type,id:s,label:ee(i.question,s),options:Ie(i.choices),required:P(i,s),disabled:I(s),class:"tw-mb-6"},null,8,["modelValue","onUpdate:modelValue","type","id","label","options","required","disabled"])),Ae(s)?(d(),y("div",{key:2,class:H([{"tw-text-slate-500":i.descriptionType==="info","tw-text-rose-500 tw-border-rose-500":i.descriptionType==="warning"},"tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"])},x(c(a)("template",{th:(m=i.description)==null?void 0:m.th,en:(k=i.description)==null?void 0:k.en})),3)):C("",!0)],2)}),256))])]),p("div",jn,[$(te,{rounded:"",id:"previous-qtn-page",label:c(a)("common.previous"),icon:"fa-solid fa-chevron-left",onClick:Le,disabled:F.value.prev===null,buttonType:"leftSlash",class:"c-btn-slate"},null,8,["label","disabled"]),Te.value?(d(),j(te,{key:0,rounded:"",id:"next-qtn-page",label:J.value?c(a)("action.submitQuestionnaire"):c(a)("common.next"),icon:J.value?"fa-solid fa-check":"fa-solid fa-chevron-right",onClick:ge,disabled:!xe.value||c(Y),isLoading:c(Y),buttonType:"rightSlash",class:"c-btn-pri"},null,8,["label","icon","disabled","isLoading"])):C("",!0)])],64))]),_:1},8,["title"]),$(ie,{visible:N.value,"onUpdate:visible":t[1]||(t[1]=i=>N.value=i),onConfirm:we,type:"warning",yesLabel:c(a)("common.submit"),noLabel:c(a)("common.cancel")},{default:S(()=>[p("div",An,[p("div",Bn,x(c(a)("instruction.confirmSubmitQuestionnaire[0]")),1),p("div",null,x(c(a)("instruction.confirmSubmitQuestionnaire[1]")),1)])]),_:1},8,["visible","yesLabel","noLabel"]),$(ie,{visible:z.value,"onUpdate:visible":t[2]||(t[2]=i=>z.value=i),type:"success",onClose:qe,noLabel:c(a)("common.leavePage"),onlyClose:""},{default:S(()=>[p("div",En,[p("div",Qn,x(c(a)("success.successSubmitQuestionnaire")),1)])]),_:1},8,["visible","noLabel"])]))}});export{Un as _,ce as s};
//# sourceMappingURL=Questionnaire.vue_vue_type_script_setup_true_lang-c78530b1.js.map
