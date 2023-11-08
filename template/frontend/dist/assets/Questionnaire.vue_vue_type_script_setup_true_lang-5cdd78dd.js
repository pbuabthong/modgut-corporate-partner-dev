import{a as Ie,b as je,c as Qe,s as Be}from"./message.esm-313bc834.js";import{ad as U,a1 as Ve,a3 as M,o as d,c as y,F as W,f as oe,a4 as b,b as p,z as Q,y as C,aB as ze,J as j,V as Ae,k as A,d as Y,u as ue,s as T,x as S,n as E,E as Ee,ah as He,t as x,e as c,G as L,C as _,h as ce,m as Ne,p as Ke,w as z,O as De,_ as le,S as ie}from"./index-106b4ec0.js";import{_ as Fe}from"./LoadingScreen.vue_vue_type_script_setup_true_lang-f3dd2f8a.js";import{_ as Re}from"./Container.vue_vue_type_script_setup_true_lang-1a4d8012.js";import{_ as re}from"./Dialog.vue_vue_type_script_setup_true_lang-db014d50.js";import{u as se}from"./loading-8a3df204.js";import{u as We}from"./dirty-08450b9b.js";import{s as Ue}from"./screen-33eb472b.js";var Me=`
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
`,Ye={root:function(s){var a=s.props;return["p-timeline p-component","p-timeline-"+a.align,"p-timeline-"+a.layout]},event:"p-timeline-event",opposite:"p-timeline-event-opposite",separator:"p-timeline-event-separator",marker:"p-timeline-event-marker",connector:"p-timeline-event-connector",content:"p-timeline-event-content"},Ge=U(Me,{name:"timeline",manual:!0}),Je=Ge.load,Xe={name:"BaseTimeline",extends:M,props:{value:null,align:{mode:String,default:"left"},layout:{mode:String,default:"vertical"},dataKey:null},css:{classes:Ye,loadStyle:Je},provide:function(){return{$parentInstance:this}}},pe={name:"Timeline",extends:Xe,methods:{getKey:function(s,a){return this.dataKey?Ve.resolveFieldData(s,this.dataKey):a},getPTOptions:function(s,a){return this.ptm(s,{context:{index:a,count:this.value.length}})}}};function Ze(e,s,a,w,m,o){return d(),y("div",b({class:e.cx("root")},e.ptm("root"),{"data-pc-name":"timeline"}),[(d(!0),y(W,null,oe(e.value,function(f,u){return d(),y("div",b({key:o.getKey(f,u),class:e.cx("event")},o.getPTOptions("event",u)),[p("div",b({class:e.cx("opposite",{index:u})},o.getPTOptions("opposite",u)),[Q(e.$slots,"opposite",{item:f,index:u})],16),p("div",b({class:e.cx("separator")},o.getPTOptions("separator",u)),[Q(e.$slots,"marker",{item:f,index:u},function(){return[p("div",b({class:e.cx("marker")},o.getPTOptions("marker",u)),null,16)]}),u!==e.value.length-1?Q(e.$slots,"connector",{key:0,item:f,index:u},function(){return[p("div",b({class:e.cx("connector")},o.getPTOptions("connector",u)),null,16)]}):C("",!0)],16),p("div",b({class:e.cx("content")},o.getPTOptions("content",u)),[Q(e.$slots,"content",{item:f,index:u})],16)],16)}),128))],16)}pe.render=Ze;var en=`
.p-inline-message {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    vertical-align: top;
}

.p-inline-message-icon-only .p-inline-message-text {
    visibility: hidden;
    width: 0;
}

.p-fluid .p-inline-message {
    display: flex;
}
`,nn={root:function(s){var a=s.props,w=s.instance;return["p-inline-message p-component p-inline-message-"+a.severity,{"p-inline-message-icon-only":!w.$slots.default}]},icon:function(s){var a=s.props;return["p-inline-message-icon",a.icon]},text:"p-inline-message-text"},tn=U(en,{name:"inlinemessage",manual:!0}),an=tn.load,ln={name:"BaseInlineMessage",extends:M,props:{severity:{type:String,default:"error"},icon:{type:String,default:void 0}},css:{classes:nn,loadStyle:an},provide:function(){return{$parentInstance:this}}},de={name:"InlineMessage",extends:ln,timeout:null,data:function(){return{visible:!0}},mounted:function(){var s=this;this.sticky||setTimeout(function(){s.visible=!1},this.life)},computed:{iconComponent:function(){return{info:Ie,success:ze,warn:je,error:Qe}[this.severity]}}};function rn(e,s,a,w,m,o){return d(),y("div",b({"aria-live":"polite",class:e.cx("root")},e.ptm("root")),[Q(e.$slots,"icon",{},function(){return[(d(),j(Ae(e.icon?"span":o.iconComponent),b({class:e.cx("icon")},e.ptm("icon")),null,16,["class"]))]}),p("span",b({class:e.cx("text")},e.ptm("text")),[Q(e.$slots,"default",{},function(){return[A(" ")]})],16)],16)}de.render=rn;const sn={class:"tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center"},on=["onClick"],un=p("i",{class:"fa-solid fa-check"},null,-1),cn=[un],pn=["onClick"],dn={class:"tw-text-slate-500 tw-text-xs"},mn=Y({__name:"VerticalTimeline",props:{events:{type:Array,required:!0},passedEvents:{type:Array,default:[]},currentIndex:{type:Number,default:-1}},emits:["click"],setup(e,{emit:s}){const a=e,w=s,{t:m}=ue();function o(r){return a.passedEvents.includes(r)}function f(r){return a.currentIndex===r}function u(r){a.events[r].isLink&&w("click",r)}return(r,q)=>(d(),y("div",null,[T(c(pe),{value:e.events,class:"w-full"},{marker:S(h=>[p("div",sn,[p("div",{onClick:O=>u(h.index),class:E([{"tw-border-emerald-700 tw-animate-pulse":f(h.index),"tw-bg-emerald-500 tw-border-emerald-500 tw-text-white":o(h.index),"tw-bg-slate-200":!o(h.index),"tw-cursor-pointer":h.item.isLink},"sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"])},[Ee(p("span",null,cn,512),[[He,o(h.index)]])],10,on)])]),content:S(h=>[p("span",{onClick:O=>u(h.index),class:E({"tw-cursor-pointer tw-underline":h.item.isLink})},x(c(m)(h.item.title)||" "),11,pn),p("div",dn,x(c(m)(h.item.subtitle)||" "),1)]),_:1},8,["value"])]))}});var vn=`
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
`,hn={root:function(s){var a=s.instance;return["p-progressbar p-component",{"p-progressbar-determinate":a.determinate,"p-progressbar-indeterminate":a.indeterminate}]},container:"p-progressbar-indeterminate-container",value:"p-progressbar-value p-progressbar-value-animate",label:"p-progressbar-label"},fn=U(vn,{name:"progressbar",manual:!0}),bn=fn.load,yn={name:"BaseProgressBar",extends:M,props:{value:{type:Number,default:null},mode:{type:String,default:"determinate"},showValue:{type:Boolean,default:!0}},css:{classes:hn,loadStyle:bn},provide:function(){return{$parentInstance:this}}},me={name:"ProgressBar",extends:yn,computed:{progressStyle:function(){return{width:this.value+"%",display:"flex"}},indeterminate:function(){return this.mode==="indeterminate"},determinate:function(){return this.mode==="determinate"}}},gn=["aria-valuenow"];function wn(e,s,a,w,m,o){return d(),y("div",b({role:"progressbar",class:e.cx("root"),"aria-valuemin":"0","aria-valuenow":e.value,"aria-valuemax":"100"},e.ptm("root")),[o.determinate?(d(),y("div",b({key:0,class:e.cx("value"),style:o.progressStyle},e.ptm("value")),[e.value!=null&&e.value!==0&&e.showValue?(d(),y("div",b({key:0,class:e.cx("label")},e.ptm("label")),[Q(e.$slots,"default",{},function(){return[A(x(e.value+"%"),1)]})],16)):C("",!0)],16)):C("",!0),o.indeterminate?(d(),y("div",b({key:1,class:e.cx("container")},e.ptm("container")),[p("div",b({class:e.cx("value")},e.ptm("value")),null,16)],16)):C("",!0)],16,gn)}me.render=wn;const qn={class:"tw-my-6"},_n=Y({__name:"ProgressBar",props:{value:{type:Number,default:-1}},setup(e){return(s,a)=>(d(),y("div",qn,[T(c(me),{value:e.value},null,8,["value"])]))}}),kn=[{q1_1:{question:{th:"ท่านเลือกรับประทานอาหารประเภทใดเป็นหลัก (เลือกตอบได้เพียง 1 ข้อ)",en:"What is your main food? (select only 1 choice)"},type:"radio",required:!0,choices:[{label:{th:"ผักและผลไม้",en:"vegetables and fruits"},value:"ผักและผลไม้"},{label:{th:"เนื้อสัตว์",en:"meat"},value:"เนื้อสัตว์"},{label:{th:"อาหารทะเล",en:"seafood"},value:"อาหารทะเล"},{label:{th:"อาหารเจ",en:"strict vegetarian food (j-food)"},value:"อาหารเจ",superscript:!0},{label:{th:"อาหารมังสวิรัติ",en:"vegetarian food"},value:"อาหารมังสวิรัติ"},{label:{th:"อาหารประเภทแป้ง (เช่น ข้าว ก๋วยเตี๋ยว และขนมปัง)",en:"carbohydrates (e.g. rice, noodle, and bread)"},value:"อาหารประเภทแป้ง"},{label:{th:"อาหารคีโต (คือ ลดคาร์โบไฮเดรตลงเหลือไม่เกิน 50 กรัมต่อวัน และเพิ่มปริมาณโปรตีนและไขมัน)",en:"keto food"},value:"อาหารคีโต"}],answer:null,descriptionType:"info",description:{th:"",en:"(1) vegetarian food (j-food): abtrain from the comsumption of animal-related diet and vegetables that have a strong flavor, such as garlic, red onions, green onions, chinese chives and parsley."}},q1_2:{question:{th:"ท่านรับประทานอาหารที่มีส่วนผสมของ นม เนย และชีส บ่อยเพียงใด เช่น ไอศครีม คุกกี้ ขนมปังบิสกิต ขนมปังกรอบ",en:"How often do you have food containing cow milk, butter, and cheese? (e.g., ice cream, cookies, biscuits, crackers)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_3:{question:{th:"ท่านรับประทานขนมขบเคี้ยวบ่อยเพียงใด",en:"How often do you have snacks?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_4:{question:{th:"ท่านรับประทานของหวานบ่อยเพียงใด เช่น ขนมไทย ลูกอม",en:"How often do you have sweets (e.g., Thai dessert, candy)?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_5:{question:{th:"ท่านรับประทานอาหารสำเร็จรูปและเนื้อสัตว์แปรรูปบ่อยเพียงใด เช่น บะหมี่กึ่งสำเร็จรูป ไส้กรอก กุนเชียง หมูยอ ปูอัด ลูกชิ้น",en:"How often do you have instant food and processed meat? (e.g., instant noodle, sausage, Chinese fat sausage, Vietnamese sausage, crab stick, meat ball)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_6:{question:{th:"ในแต่ละวัน ท่านดื่มน้ำมากแค่ไหน",en:"How much water do you drink in a day?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 แก้ว",en:"less than 5 glasses"},value:"น้อยกว่า 5 แก้ว"},{label:{th:"ประมาณ 5 แก้ว",en:"about 5 glasses"},value:"ประมาณ 5 แก้ว"},{label:{th:"ประมาณ 6 แก้ว",en:"about 6 glasses"},value:"ประมาณ 6 แก้ว"},{label:{th:"ประมาณ 8 แก้ว",en:"about 8 glasses"},value:"ประมาณ 8 แก้ว"},{label:{th:"มากกว่า 8 แก้ว",en:"more than 8 glasses"},value:"มากกว่า 8 แก้ว"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_7:{question:{th:"ท่านดื่มเครื่องดื่มที่มีน้ำตาลเป็นส่วนผสมบ่อยเพียงใด เช่น น้ำอัดลม น้ำผลไม้ ชานมไข่มุก กาแฟเย็น ชาเย็น",en:"How often do you have sugary drinks? (e.g., soft drink, juice, bubble milk tea, iced coffee, iced tea)"},type:"radio",required:!0,choices:[{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_8:{question:{th:"ท่านรับประทานอาหารโปรไบโอติกส์ประเภทใดบ้าง (กรุณาข้ามข้อนี้ไป หากท่านไม่ได้รับประทาน)",en:"What kind of probiotics do you take? (Skip this question if you do not take)"},type:"checkbox",required:!1,choices:[{label:{th:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด",en:"Probiotic instant powder/capsule"},value:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด"},{label:{th:"กิมจิ",en:"Kimchi"},value:"กิมจิ"},{label:{th:"ชาหมัก",en:"Kombucha"},value:"ชาหมัก"},{label:{th:"โยเกิร์ต",en:"Yogurt"},value:"โยเกิร์ต"},{label:{th:"คีเฟอร์",en:"Kefir"},value:"คีเฟอร์"},{label:{th:"ผักดอง",en:"Pickles"},value:"ผักดอง"},{label:{th:"เทมเป",en:"Tempeh"},value:"เทมเป"},{label:{th:"นัตโตะ",en:"Nutto"},value:"นัตโตะ"},{label:{th:"อื่น ๆ โปรดระบุ ....",en:"others please specify ..."},value:"อื่น ๆ โปรดระบุ ...."}],answer:[],descriptionType:"info",description:null},q1_9:{question:{th:'โปรดระบุชื่ออาหารโปรไบโอติกส์ (กรณีที่ตอบ ""อื่น ๆ"" ในข้อ 1.8)',en:'Please specify probiotics that you take (Answer if you select "others" in 1.8)'},type:"tags",required:!1,choices:[],answer:[],descriptionType:"info",description:null},q1_10:{question:{th:'ท่านรับประทานอาหารโปรไบโอติกส์บ่อยเพียงใด (กรณีที่ตอบ ""ท่านรับประทานอาหารโปรไบโอติกส์"" ในข้อ 1.8)',en:"How often do you have probiotic food? (Answer if you take probiotics, e.g., Kimchi, Kombucha, Yogurt, etc. in 1.8)"},type:"radio",required:!1,choices:[{label:{th:"น้อยกว่า 1 ครั้งต่อสัปดาห์",en:"less than once per week"},value:"น้อยกว่า 1 ครั้งต่อสัปดาห์"},{label:{th:"1-2 ครั้งต่อสัปดาห์",en:"1-2 times per week"},value:"1-2 ครั้งต่อสัปดาห์"},{label:{th:"3-5 ครั้งต่อสัปดาห์",en:"3-5 times per week"},value:"3-5 ครั้งต่อสัปดาห์"},{label:{th:"6-7 ครั้งต่อสัปดาห์",en:"6-7 times per week"},value:"6-7 ครั้งต่อสัปดาห์"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q2_1:{question:{th:"ท่านนอนวันละกี่ชั่วโมงโดยเฉลี่ย",en:"How many hours a day do you sleep on average?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 ชั่วโมง",en:"less than 5 hours"},value:"น้อยกว่า 5 ชั่วโมง"},{label:{th:"5-6 ชั่วโมง",en:"5-6 hours"},value:"5-6 ชั่วโมง"},{label:{th:"6-7 ชั่วโมง",en:"6-7 hours"},value:"6-7 ชั่วโมง"},{label:{th:"7-8 ชั่วโมง",en:"7-8 hours"},value:"7-8 ชั่วโมง"},{label:{th:"มากกว่า 8 ชั่วโมง",en:"more than 8 hours"},value:"มากกว่า 8 ชั่วโมง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_2:{question:{th:"ท่านออกกำลังกายบ่อยแค่ไหน",en:"How often do you exercise?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย",en:"never"},value:"ไม่เคย"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_3:{question:{th:"ท่านรู้สึกเครียดหรือวิตกกังวลบ่อยเพียงใด",en:"How often do you feel stressed or anxious?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"}],answer:null,descriptionType:"info",description:null},q2_4:{question:{th:"ท่านสูบบุหรี่บ่อยเพียงใด",en:"How often do you smoke?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ เลิกไปแล้ว",en:"never or quitted"},value:"ไม่เคย หรือ เลิกไปแล้ว"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_5:{question:{th:"ท่านดื่มเครื่องดื่มที่มีแอลกอฮอล์เป็นส่วนผสมบ่อยเพียงใด",en:"How often do you drink alcoholic beverage?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q3_1:{question:{th:"ท่านมีอาการแพ้แลคโตส (Lactose) หรือไม่",en:"Are you lactose intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_2:{question:{th:"ท่านมีอาการแพ้กลูเตน (Gluten) หรือไม่",en:"Are you gluten intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_3:{question:{th:"ท่านกำลังตั้งครรภ์อยู่หรือไม่",en:"Are you getting pregnant?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_4:{question:{th:"ท่านเกิดโดยการผ่าคลอดหรือไม่",en:"Were you born by caesaraen section?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_5:{question:{th:"ในวัยแรกเกิด (0-6 เดือน) ท่านรับประทานอาหารประเภทใดเป็นหลัก",en:"What was your main food in your infant age (0-6 months)?"},type:"radio",required:!0,choices:[{label:{th:"น้ำนมแม่",en:"breast milk"},value:"น้ำนมแม่"},{label:{th:"อาหารสำหรับเด็กแรกเกิด/นมผง",en:"formulated milk"},value:"อาหารสำหรับเด็กแรกเกิด/นมผง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_6:{question:{th:"ท่านมีปัญหาเรื่องฟันผุ ปวดฟัน และเหงือกอักเสบบ่อยเพียงใด",en:"How often do you have tooth decay and gingivitis?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"ทุก 6 เดือน",en:"every 6 months"},value:"ทุก 6 เดือน"},{label:{th:"ทุก 1 ปี",en:"every year"},value:"ทุก 1 ปี"},{label:{th:"มากกว่า 1 ปี",en:"more than 1 year"},value:"มากกว่า 1 ปี"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_7:{question:{th:"ท่านรับประทานยาปฏิชีวนะ ครั้งล่าสุดเมื่อไหร่",en:"When was the last time you took antibiotics?"},type:"radio",required:!0,choices:[{label:{th:"ภายใน 1 เดือนที่ผ่านมา",en:"within a month"},value:"ภายใน 1 เดือนที่ผ่านมา"},{label:{th:"2-3 เดือน",en:"2-3 months ago"},value:"2-3 เดือน"},{label:{th:"4-6 เดือน",en:"4-6 months ago"},value:"4-6 เดือน"},{label:{th:"7 เดือน - 1 ปี",en:"7 months - 1 year ago"},value:"7 เดือน - 1 ปี"},{label:{th:"นานกว่า 1 ปี / ไม่เคย",en:"more than 1 year / never"},value:"นานกว่า 1 ปี / ไม่เคย"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"warning",description:{th:"คำเตือน: คุณรับประทานยาปฏิชีวนะ ภายใน 1 เดือนที่ผ่านมา ซึ่งอาจทำให้ความหลากหลายของจุลินทรีย์ลดลงและผลตรวจที่ได้ไม่สัมพันธ์กับภาวะปกติที่ควรจะเป็นของคุณ",en:"Warning: You took antibiotics within a month, which may reduce the diversity of bacteria and the result may not reflect your normal condition."}},q3_8:{question:{th:"ท่านถ่ายอุจจาระบ่อยเพียงใด",en:"How often do you poop?"},type:"radio",required:!0,choices:[{label:{th:"นานกว่า 2-3 วัน ครั้ง",en:"1 time in 2-3 days"},value:"นานกว่า 2-3 วัน ครั้ง"},{label:{th:"2-3 วันครั้ง",en:"2-3 days per time"},value:"2-3 วันครั้ง"},{label:{th:"ทุกวัน วันละ 1 ครั้ง",en:"once a day"},value:"ทุกวัน วันละ 1 ครั้ง"},{label:{th:"ทุกวัน มากกว่า 1 ครั้ง",en:"more than 1 times per day"},value:"ทุกวัน มากกว่า 1 ครั้ง"}],answer:null,descriptionType:"info",description:null},q3_9:{question:{th:"โดยปกติลักษณะอุจจาระของท่านเป็นแบบไหน",en:"What does your stool look like?"},type:"radio",required:!0,choices:[{label:{th:"อุจจาระมีลักษณะแยกกันเป็นก้อน ๆ คล้ายเมล็ดถั่ว (ชับถ่ายยาก)",en:"Seperate hard lumps"},image:"/images/stools/type_1.webp",value:"ประเภทที่ 1"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่เป็นก้อน พื้นผิวนูน ๆ ไม่เรียบ",en:"Lumpy and sausage like"},image:"/images/stools/type_2.webp",value:"ประเภทที่ 2"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่มีรอยแตกที่พื้นผิว",en:"A sausage shapre with cracks in the surface"},image:"/images/stools/type_3.webp",value:"ประเภทที่ 3"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก หรือ งู พื้นผิวเรียบและอ่อนนุ่ม",en:"Like a smooth, soft sausage or snake"},image:"/images/stools/type_4.webp",value:"ประเภทที่ 4"},{label:{th:"อุจจาระมีลักษณะเป็นก้อนนุ่ม แยกกันเป็นก้อน ๆ",en:"Soft blobs with clear-cut edges"},image:"/images/stools/type_5.webp",value:"ประเภทที่ 5"},{label:{th:"อุจจาระมีลักษณะอ่อน มีขอบหยัก หนาอ่อนนุ่ม",en:"Mushy consistency with ragged edges"},image:"/images/stools/type_6.webp",value:"ประเภทที่ 6"},{label:{th:"อุจจาระมีลักษณะเป็นน้ำ เหลว ไม่เป็นก้อน",en:"Liquid consistency with no solid pieces"},image:"/images/stools/type_7.webp",value:"ประเภทที่ 7"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}}];function xn(){const e=L(),s=L(kn),a=L({finish_p1:!1,finish_p2:!1,finish_p3:!1}),w=_(()=>{const f={};return s.value.forEach(u=>{for(const[r,q]of Object.entries(u))f[r]=q}),f});function m(f){const u={};return Object.entries(s.value[f]).forEach(([r,q])=>u[r]=q.answer),u}async function o(f){const u={params:{hash_code:f}},r=await ce.get("/api/questionnaire/answer",u);return e.value=r.data.id,Object.entries(w.value).forEach(([q,h])=>{const O=r.data[q],H=["tags","checkbox"].includes(h.type);h.answer=H&&O?O.split("|"):O}),Object.entries(a.value).forEach(([q,h])=>{a.value[q]=r.data[q]}),r.data}return{id:e,questionnaires:s,listOfQuestions:w,finishState:a,getCurrentAnswersByPageIndex:m,getQuestionnaireAnswers:o}}const $n=L([{title:"qtn.label.section_1",subtitle:"qtn.sub_label.section_1",icon:"fa-solid fa-id-card-clip",isLink:!0},{title:"qtn.label.section_2",subtitle:"qtn.sub_label.section_2",icon:"fa-solid fa-flask",isLink:!0},{title:"qtn.label.section_3",subtitle:"qtn.sub_label.section_3",icon:"fa-solid fa-file-import",isLink:!0}]),Tn={class:"tw-grid tw-grid-cols-1 xl:tw-grid-cols-3 tw-gap-6"},Sn={class:"xl:tw-order-last"},Cn={class:"tw-border tw-rounded-lg tw-py-6"},Ln={class:"tw-col-span-2"},On={class:"tw-flex tw-justify-between"},Pn={class:"tw-text-center"},In={class:"tw-text-lg tw-font-medium tw-mb-3"},jn={class:"tw-text-center"},Qn={class:"tw-text-lg tw-font-medium tw-mb-3"},Dn=Y({__name:"Questionnaire",props:{customer:{type:Object,required:!0},hashCode:{type:String,required:!0}},setup(e){const s=e,{t:a,locale:w}=ue(),m=Ne(),o=Ke(),{id:f,listOfQuestions:u,questionnaires:r,finishState:q,getCurrentAnswersByPageIndex:h,getQuestionnaireAnswers:O}=xn(),{isLoading:H,loadError:N,setLoading:ve}=se(),K=L(!1),D=L(!1),G=L(!0),J=_(()=>{const t=r.value.findIndex(n=>Object.entries(n).filter(([l,i])=>I(i,l)).some(([l,i])=>{var v;return i.answer===null||!((v=i.answer)!=null&&v.length)}));return t===-1?1:t+1}),g=_(()=>parseInt(m.query.page)-1),F=_(()=>{let t=g.value,n=g.value+2;return t<1&&(t=null),n>r.value.length&&(n=null),{prev:t,next:n}}),he=_(()=>r.value[g.value]),$=_(()=>Object.values(q.value).every(t=>t));async function fe(){if(g.value===r.value.length-1)return K.value=!0;await ne(),R(),o.push({query:{...m.query,page:F.value.next}})}async function be(){$.value||await ne(),R(),o.push({query:{...m.query,page:1}}),D.value=!0}function ye(){o.push({name:"dashboard"})}function ge(t){o.push({query:{...m.query,page:t+1}})}async function we(){try{await O(s.hashCode),m.query.page||(m.meta.bypass=!0,o.replace({query:{...m.query,page:J.value}}))}catch{G.value=!1,N.value=a("error.getQuestionnaire")}finally{ve(!1)}}we(),m.query.page||(m.meta.bypass=!0,o.replace({query:{...m.query,page:J.value}}));const{isLoading:X,setLoading:Z}=se(!1),qe=_(()=>xe()),_e=_(()=>$.value&&g.value!==r.value.length-1||!$.value),ee=_(()=>g.value===r.value.length-1),ke=_(()=>{const t=Object.entries(u.value).filter(([l,i])=>!P(l)&&I(i,l)).length,n=Object.entries(u.value).filter(([l,i])=>{var v;return!P(l)&&I(i,l)&&(i.answer||((v=i.answer)==null?void 0:v.length))}).length;return $.value?100:Math.round(n/t*100)});function xe(t=void 0){var l;const n=r.value[t||t===0?t:g.value];for(const i in n){const v=n[i];if(I(v,i)&&(!v.answer||!((l=v.answer)!=null&&l.length)))return!1}return!0}async function ne(){try{Z(!0);const t={questionnaire_id:f.value,page:g.value+1,answers:h(g.value)};await ce.put("/api/questionnaire/answer",t,De()),q.value[`finish_p${g.value+1}`]=!0}catch(t){console.log(t)}finally{Z(!1)}}const{setDirty:$e,clearDirty:R}=We();z(r.value,()=>$.value||$e());function Te(){R(),o.push({query:{...m.query,page:F.value.prev}})}z(g,()=>Ue());const te=_(()=>({processes:$n.value,currentIndex:parseInt(m.query.page)-1})),Se=_(()=>r.value.map((n,l)=>Object.entries(n).filter(([v,k])=>I(k,v)).every(([v,k])=>{var V;return k.answer!==null&&((V=k.answer)==null?void 0:V.length)})?l:null).filter(n=>n!==null));function ae(t,n){return`${n.substring(1,n.length).replace("_",".")}. ${a("template",{th:t.th,en:t.en})}`}function Ce(t){return t.map(n=>({label:a("template",{th:n.label.th,en:n.label.en}),value:n.value,superscript:w.value==="en"?n.superscript:void 0,image:n.image}))}const B=L("");function Le(t){const n=t.target,i=r.value[g.value][n.id].answer;B.value&&!i.includes(B.value)&&i.push(B.value),B.value=""}function Oe(t,n,l){const i=r.value[g.value][l];i.answer&&i.answer.splice(n,1)}function P(t){var l,i;if(!G.value||$.value)return!0;const n=r.value[0].q1_8;switch(t){case"q1_9":const v=n.choices[n.choices.length-1].value;return!((l=n.answer)!=null&&l.includes(v));case"q1_10":return!((i=n.answer)!=null&&i.length);case"q3_3":return s.customer.gender==="male";default:return!1}}function I(t,n){switch(n){case"q1_9":case"q1_10":return!P(n);default:return t.required}}function Pe(t){switch(t){case"q1_1":return w.value==="en";case"q3_7":return r.value[2].q3_7.answer==="ภายใน 1 เดือนที่ผ่านมา"}}return z(s.customer,t=>{const n=r.value[2].q3_3;t.gender==="male"&&(n.answer="ไม่ใช่")}),z(r.value[0].q1_8,t=>{var v,k;const n=r.value[0].q1_9,l=t.choices[t.choices.length-1].value;(v=t.answer)!=null&&v.includes(l)||(n.answer=[]);const i=r.value[0].q1_10;(k=t.answer)!=null&&k.length||(i.answer="")}),(t,n)=>(d(),y("div",null,[T(Re,{title:c(a)("title.questionnaire"),bordered:""},{headerRight:S(()=>[$.value?(d(),j(c(de),{key:0,severity:"success",class:"tw-capitalize"},{default:S(()=>[A(x(c(a)("success.completedQuestionnaire")),1)]),_:1})):C("",!0)]),default:S(()=>[c(H)?(d(),j(Fe,{key:0})):(d(),y(W,{key:1},[c(N)?(d(),j(c(Be),{key:0,severity:"error",closable:!1},{default:S(()=>[A(x(c(N)),1)]),_:1})):C("",!0),T(_n,{value:ke.value},null,8,["value"]),p("div",Tn,[p("div",Sn,[p("div",Cn,[T(mn,{events:te.value.processes,passedEvents:Se.value,currentIndex:te.value.currentIndex,onClick:ge},null,8,["events","passedEvents","currentIndex"])])]),p("div",Ln,[(d(!0),y(W,null,oe(he.value,(l,i)=>{var v,k;return d(),y("div",{class:E([{"tw-rounded-lg tw-py-3 tw-cursor-not-allowed":P(i),"tw-bg-slate-100 tw-opacity-30":P(i)&&!$.value},"tw-px-3 tw-my-3"])},[l.type==="tags"?(d(),j(le,{key:0,modelValue:B.value,"onUpdate:modelValue":n[0]||(n[0]=V=>B.value=V),type:"tags",id:i,label:ae(l.question,i),required:I(l,i),tags:l.answer||[],onOnPressEnter:Le,onOnTagRemove:Oe,disabled:P(i),class:"tw-mb-6"},null,8,["modelValue","id","label","required","tags","disabled"])):(d(),j(le,{key:1,modelValue:l.answer,"onUpdate:modelValue":V=>l.answer=V,type:l.type,id:i,label:ae(l.question,i),options:Ce(l.choices),required:I(l,i),disabled:P(i),class:"tw-mb-6"},null,8,["modelValue","onUpdate:modelValue","type","id","label","options","required","disabled"])),Pe(i)?(d(),y("div",{key:2,class:E([{"tw-text-slate-500":l.descriptionType==="info","tw-text-rose-500 tw-border-rose-500":l.descriptionType==="warning"},"tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"])},x(c(a)("template",{th:(v=l.description)==null?void 0:v.th,en:(k=l.description)==null?void 0:k.en})),3)):C("",!0)],2)}),256))])]),p("div",On,[T(ie,{rounded:"",id:"previous-qtn-page",label:c(a)("common.previous"),icon:"fa-solid fa-chevron-left",onClick:Te,disabled:F.value.prev===null,buttonType:"leftSlash",class:"c-btn-slate"},null,8,["label","disabled"]),_e.value?(d(),j(ie,{key:0,rounded:"",id:"next-qtn-page",label:ee.value?c(a)("action.submitQuestionnaire"):c(a)("common.next"),icon:ee.value?"fa-solid fa-check":"fa-solid fa-chevron-right",onClick:fe,disabled:!qe.value||c(X),isLoading:c(X),buttonType:"rightSlash",class:"c-btn-pri"},null,8,["label","icon","disabled","isLoading"])):C("",!0)])],64))]),_:1},8,["title"]),T(re,{visible:K.value,"onUpdate:visible":n[1]||(n[1]=l=>K.value=l),onConfirm:be,type:"warning",yesLabel:c(a)("common.submit"),noLabel:c(a)("common.cancel")},{default:S(()=>[p("div",Pn,[p("div",In,x(c(a)("instruction.confirmSubmitQuestionnaire[0]")),1),p("div",null,x(c(a)("instruction.confirmSubmitQuestionnaire[1]")),1)])]),_:1},8,["visible","yesLabel","noLabel"]),T(re,{visible:D.value,"onUpdate:visible":n[2]||(n[2]=l=>D.value=l),type:"success",onClose:ye,noLabel:c(a)("common.leavePage"),yesLabel:"null"},{default:S(()=>[p("div",jn,[p("div",Qn,x(c(a)("success.successSubmitQuestionnaire")),1)])]),_:1},8,["visible","noLabel"])]))}});export{Dn as _,pe as s};
//# sourceMappingURL=Questionnaire.vue_vue_type_script_setup_true_lang-5cdd78dd.js.map
