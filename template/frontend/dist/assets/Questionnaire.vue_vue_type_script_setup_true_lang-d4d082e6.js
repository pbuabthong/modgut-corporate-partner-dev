import{a as Pe,b as je,s as Be}from"./message.esm-3269ffd3.js";import{a4 as M,a6 as Qe,a8 as U,o as m,c as y,F as D,h as re,a9 as b,b as d,E as j,A as C,aM as Ae,aY as Ee,y as P,Y as Ve,k as V,d as W,u as se,x as $,B as S,n as H,J as He,al as ze,t as x,e as p,s as L,q,i as oe,X as Ne,m as Fe,p as Ke,w as E,P as Re,V as te,_ as ae}from"./index-de07f47b.js";import{_ as De}from"./LoadingScreen.vue_vue_type_script_setup_true_lang-2789e370.js";import{_ as Me}from"./Container.vue_vue_type_script_setup_true_lang-790ebbcd.js";import{_ as ie}from"./Dialog.vue_vue_type_script_setup_true_lang-78e4d99a.js";import{u as le}from"./loading-289b372f.js";import{u as Ue}from"./dirty-c33c9ced.js";import{s as We}from"./screen-33eb472b.js";var Ye=`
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
`,Je={root:function(s){var a=s.props;return["p-timeline p-component","p-timeline-"+a.align,"p-timeline-"+a.layout]},event:"p-timeline-event",opposite:"p-timeline-event-opposite",separator:"p-timeline-event-separator",marker:"p-timeline-event-marker",connector:"p-timeline-event-connector",content:"p-timeline-event-content"},Ge=M.extend({name:"timeline",css:Ye,classes:Je}),Xe={name:"BaseTimeline",extends:U,props:{value:null,align:{mode:String,default:"left"},layout:{mode:String,default:"vertical"},dataKey:null},style:Ge,provide:function(){return{$parentInstance:this}}},ue={name:"Timeline",extends:Xe,methods:{getKey:function(s,a){return this.dataKey?Qe.resolveFieldData(s,this.dataKey):a},getPTOptions:function(s,a){return this.ptm(s,{context:{index:a,count:this.value.length}})}}};function Ze(e,s,a,w,h,u){return m(),y("div",b({class:e.cx("root")},e.ptm("root"),{"data-pc-name":"timeline"}),[(m(!0),y(D,null,re(e.value,function(_,o){return m(),y("div",b({key:u.getKey(_,o),class:e.cx("event")},u.getPTOptions("event",o)),[d("div",b({class:e.cx("opposite",{index:o})},u.getPTOptions("opposite",o)),[j(e.$slots,"opposite",{item:_,index:o})],16),d("div",b({class:e.cx("separator")},u.getPTOptions("separator",o)),[j(e.$slots,"marker",{item:_,index:o},function(){return[d("div",b({class:e.cx("marker")},u.getPTOptions("marker",o)),null,16)]}),o!==e.value.length-1?j(e.$slots,"connector",{key:0,item:_,index:o},function(){return[d("div",b({class:e.cx("connector")},u.getPTOptions("connector",o)),null,16)]}):C("",!0)],16),d("div",b({class:e.cx("content")},u.getPTOptions("content",o)),[j(e.$slots,"content",{item:_,index:o})],16)],16)}),128))],16)}ue.render=Ze;var en=`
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
`,nn={root:function(s){var a=s.props,w=s.instance;return["p-inline-message p-component p-inline-message-"+a.severity,{"p-inline-message-icon-only":!w.$slots.default}]},icon:function(s){var a=s.props;return["p-inline-message-icon",a.icon]},text:"p-inline-message-text"},tn=M.extend({name:"inlinemessage",css:en,classes:nn}),an={name:"BaseInlineMessage",extends:U,props:{severity:{type:String,default:"error"},icon:{type:String,default:void 0}},style:tn,provide:function(){return{$parentInstance:this}}},ce={name:"InlineMessage",extends:an,timeout:null,data:function(){return{visible:!0}},mounted:function(){var s=this;this.sticky||setTimeout(function(){s.visible=!1},this.life)},computed:{iconComponent:function(){return{info:Pe,success:Ae,warn:je,error:Ee}[this.severity]}}};function ln(e,s,a,w,h,u){return m(),y("div",b({role:"alert","aria-live":"assertive","aria-atomic":"true",class:e.cx("root")},e.ptm("root")),[j(e.$slots,"icon",{},function(){return[(m(),P(Ve(e.icon?"span":u.iconComponent),b({class:e.cx("icon")},e.ptm("icon")),null,16,["class"]))]}),d("span",b({class:e.cx("text")},e.ptm("text")),[j(e.$slots,"default",{},function(){return[V(" ")]})],16)],16)}ce.render=ln;const rn={class:"tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center"},sn=["onClick"],on=d("i",{class:"fa-solid fa-check"},null,-1),un=[on],cn=["onClick"],pn={class:"tw-text-slate-500 tw-text-xs"},dn=W({__name:"VerticalTimeline",props:{events:{type:Array,required:!0},passedEvents:{type:Array,default:[]},currentIndex:{type:Number,default:-1}},emits:["click"],setup(e,{emit:s}){const a=e,w=s,{t:h}=se();function u(r){return a.passedEvents.includes(r)}function _(r){return a.currentIndex===r}function o(r){a.events[r].isLink&&w("click",r)}return(r,f)=>(m(),y("div",null,[$(p(ue),{value:e.events,class:"w-full"},{marker:S(c=>[d("div",rn,[d("div",{onClick:B=>o(c.index),class:H([{"tw-border-emerald-700 tw-animate-pulse":_(c.index),"tw-bg-emerald-500 tw-border-emerald-500 tw-text-white":u(c.index),"tw-bg-slate-200":!u(c.index),"tw-cursor-pointer":c.item.isLink},"sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"])},[He(d("span",null,un,512),[[ze,u(c.index)]])],10,sn)])]),content:S(c=>[d("span",{onClick:B=>o(c.index),class:H({"tw-cursor-pointer tw-underline":c.item.isLink})},x(p(h)(c.item.title)||" "),11,cn),d("div",pn,x(p(h)(c.item.subtitle)||" "),1)]),_:1},8,["value"])]))}});var mn=`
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
`,vn={root:function(s){var a=s.instance;return["p-progressbar p-component",{"p-progressbar-determinate":a.determinate,"p-progressbar-indeterminate":a.indeterminate}]},container:"p-progressbar-indeterminate-container",value:"p-progressbar-value p-progressbar-value-animate",label:"p-progressbar-label"},hn=M.extend({name:"progressbar",css:mn,classes:vn}),fn={name:"BaseProgressBar",extends:U,props:{value:{type:Number,default:null},mode:{type:String,default:"determinate"},showValue:{type:Boolean,default:!0}},style:hn,provide:function(){return{$parentInstance:this}}},pe={name:"ProgressBar",extends:fn,computed:{progressStyle:function(){return{width:this.value+"%",display:"flex"}},indeterminate:function(){return this.mode==="indeterminate"},determinate:function(){return this.mode==="determinate"}}},bn=["aria-valuenow"];function yn(e,s,a,w,h,u){return m(),y("div",b({role:"progressbar",class:e.cx("root"),"aria-valuemin":"0","aria-valuenow":e.value,"aria-valuemax":"100"},e.ptm("root")),[u.determinate?(m(),y("div",b({key:0,class:e.cx("value"),style:u.progressStyle},e.ptm("value")),[e.value!=null&&e.value!==0&&e.showValue?(m(),y("div",b({key:0,class:e.cx("label")},e.ptm("label")),[j(e.$slots,"default",{},function(){return[V(x(e.value+"%"),1)]})],16)):C("",!0)],16)):C("",!0),u.indeterminate?(m(),y("div",b({key:1,class:e.cx("container")},e.ptm("container")),[d("div",b({class:e.cx("value")},e.ptm("value")),null,16)],16)):C("",!0)],16,bn)}pe.render=yn;const gn={class:"tw-my-6"},wn=W({__name:"ProgressBar",props:{value:{type:Number,default:-1}},setup(e){return(s,a)=>(m(),y("div",gn,[$(p(pe),{value:e.value},null,8,["value"])]))}}),qn=[{q1_1:{question:{th:"ท่านเลือกรับประทานอาหารประเภทใดเป็นหลัก (เลือกตอบได้เพียง 1 ข้อ)",en:"What is your main food? (select only 1 choice)"},type:"radio",required:!0,choices:[{label:{th:"ผักและผลไม้",en:"vegetables and fruits"},value:"ผักและผลไม้"},{label:{th:"เนื้อสัตว์",en:"meat"},value:"เนื้อสัตว์"},{label:{th:"อาหารทะเล",en:"seafood"},value:"อาหารทะเล"},{label:{th:"อาหารเจ",en:"strict vegetarian food (j-food)"},value:"อาหารเจ",superscript:!0},{label:{th:"อาหารมังสวิรัติ",en:"vegetarian food"},value:"อาหารมังสวิรัติ"},{label:{th:"อาหารประเภทแป้ง (เช่น ข้าว ก๋วยเตี๋ยว และขนมปัง)",en:"carbohydrates (e.g. rice, noodle, and bread)"},value:"อาหารประเภทแป้ง"},{label:{th:"อาหารคีโต (คือ ลดคาร์โบไฮเดรตลงเหลือไม่เกิน 50 กรัมต่อวัน และเพิ่มปริมาณโปรตีนและไขมัน)",en:"keto food"},value:"อาหารคีโต"}],answer:null,descriptionType:"info",description:{th:"",en:"(1) vegetarian food (j-food): abtrain from the comsumption of animal-related diet and vegetables that have a strong flavor, such as garlic, red onions, green onions, chinese chives and parsley."}},q1_2:{question:{th:"ท่านรับประทานอาหารที่มีส่วนผสมของ นม เนย และชีส บ่อยเพียงใด เช่น ไอศครีม คุกกี้ ขนมปังบิสกิต ขนมปังกรอบ",en:"How often do you have food containing cow milk, butter, and cheese? (e.g., ice cream, cookies, biscuits, crackers)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_3:{question:{th:"ท่านรับประทานขนมขบเคี้ยวบ่อยเพียงใด",en:"How often do you have snacks?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_4:{question:{th:"ท่านรับประทานของหวานบ่อยเพียงใด เช่น ขนมไทย ลูกอม",en:"How often do you have sweets (e.g., Thai dessert, candy)?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_5:{question:{th:"ท่านรับประทานอาหารสำเร็จรูปและเนื้อสัตว์แปรรูปบ่อยเพียงใด เช่น บะหมี่กึ่งสำเร็จรูป ไส้กรอก กุนเชียง หมูยอ ปูอัด ลูกชิ้น",en:"How often do you have instant food and processed meat? (e.g., instant noodle, sausage, Chinese fat sausage, Vietnamese sausage, crab stick, meat ball)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_6:{question:{th:"ในแต่ละวัน ท่านดื่มน้ำมากแค่ไหน",en:"How much water do you drink in a day?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 แก้ว",en:"less than 5 glasses"},value:"น้อยกว่า 5 แก้ว"},{label:{th:"ประมาณ 5 แก้ว",en:"about 5 glasses"},value:"ประมาณ 5 แก้ว"},{label:{th:"ประมาณ 6 แก้ว",en:"about 6 glasses"},value:"ประมาณ 6 แก้ว"},{label:{th:"ประมาณ 8 แก้ว",en:"about 8 glasses"},value:"ประมาณ 8 แก้ว"},{label:{th:"มากกว่า 8 แก้ว",en:"more than 8 glasses"},value:"มากกว่า 8 แก้ว"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_7:{question:{th:"ท่านดื่มเครื่องดื่มที่มีน้ำตาลเป็นส่วนผสมบ่อยเพียงใด เช่น น้ำอัดลม น้ำผลไม้ ชานมไข่มุก กาแฟเย็น ชาเย็น",en:"How often do you have sugary drinks? (e.g., soft drink, juice, bubble milk tea, iced coffee, iced tea)"},type:"radio",required:!0,choices:[{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_8:{question:{th:"ท่านรับประทานอาหารโปรไบโอติกส์ประเภทใดบ้าง (กรุณาข้ามข้อนี้ไป หากท่านไม่ได้รับประทาน)",en:"What kind of probiotics do you take? (Skip this question if you do not take)"},type:"checkbox",required:!1,choices:[{label:{th:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด",en:"Probiotic instant powder/capsule"},value:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด"},{label:{th:"กิมจิ",en:"Kimchi"},value:"กิมจิ"},{label:{th:"ชาหมัก",en:"Kombucha"},value:"ชาหมัก"},{label:{th:"โยเกิร์ต",en:"Yogurt"},value:"โยเกิร์ต"},{label:{th:"คีเฟอร์",en:"Kefir"},value:"คีเฟอร์"},{label:{th:"ผักดอง",en:"Pickles"},value:"ผักดอง"},{label:{th:"เทมเป",en:"Tempeh"},value:"เทมเป"},{label:{th:"นัตโตะ",en:"Nutto"},value:"นัตโตะ"},{label:{th:"อื่น ๆ โปรดระบุ ....",en:"others please specify ..."},value:"อื่น ๆ โปรดระบุ ...."}],answer:[],descriptionType:"info",description:null},q1_9:{question:{th:'โปรดระบุชื่ออาหารโปรไบโอติกส์ (กรณีที่ตอบ ""อื่น ๆ"" ในข้อ 1.8)',en:'Please specify probiotics that you take (Answer if you select "others" in 1.8)'},type:"tags",required:!1,choices:[],answer:[],descriptionType:"info",description:null},q1_10:{question:{th:'ท่านรับประทานอาหารโปรไบโอติกส์บ่อยเพียงใด (กรณีที่ตอบ ""ท่านรับประทานอาหารโปรไบโอติกส์"" ในข้อ 1.8)',en:"How often do you have probiotic food? (Answer if you take probiotics, e.g., Kimchi, Kombucha, Yogurt, etc. in 1.8)"},type:"radio",required:!1,choices:[{label:{th:"น้อยกว่า 1 ครั้งต่อสัปดาห์",en:"less than once per week"},value:"น้อยกว่า 1 ครั้งต่อสัปดาห์"},{label:{th:"1-2 ครั้งต่อสัปดาห์",en:"1-2 times per week"},value:"1-2 ครั้งต่อสัปดาห์"},{label:{th:"3-5 ครั้งต่อสัปดาห์",en:"3-5 times per week"},value:"3-5 ครั้งต่อสัปดาห์"},{label:{th:"6-7 ครั้งต่อสัปดาห์",en:"6-7 times per week"},value:"6-7 ครั้งต่อสัปดาห์"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q2_1:{question:{th:"ท่านนอนวันละกี่ชั่วโมงโดยเฉลี่ย",en:"How many hours a day do you sleep on average?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 ชั่วโมง",en:"less than 5 hours"},value:"น้อยกว่า 5 ชั่วโมง"},{label:{th:"5-6 ชั่วโมง",en:"5-6 hours"},value:"5-6 ชั่วโมง"},{label:{th:"6-7 ชั่วโมง",en:"6-7 hours"},value:"6-7 ชั่วโมง"},{label:{th:"7-8 ชั่วโมง",en:"7-8 hours"},value:"7-8 ชั่วโมง"},{label:{th:"มากกว่า 8 ชั่วโมง",en:"more than 8 hours"},value:"มากกว่า 8 ชั่วโมง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_2:{question:{th:"ท่านออกกำลังกายบ่อยแค่ไหน",en:"How often do you exercise?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย",en:"never"},value:"ไม่เคย"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_3:{question:{th:"ท่านรู้สึกเครียดหรือวิตกกังวลบ่อยเพียงใด",en:"How often do you feel stressed or anxious?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"}],answer:null,descriptionType:"info",description:null},q2_4:{question:{th:"ท่านสูบบุหรี่บ่อยเพียงใด",en:"How often do you smoke?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ เลิกไปแล้ว",en:"never or quitted"},value:"ไม่เคย หรือ เลิกไปแล้ว"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_5:{question:{th:"ท่านดื่มเครื่องดื่มที่มีแอลกอฮอล์เป็นส่วนผสมบ่อยเพียงใด",en:"How often do you drink alcoholic beverage?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q3_1:{question:{th:"ท่านมีอาการแพ้แลคโตส (Lactose) หรือไม่",en:"Are you lactose intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_2:{question:{th:"ท่านมีอาการแพ้กลูเตน (Gluten) หรือไม่",en:"Are you gluten intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_3:{question:{th:"ท่านกำลังตั้งครรภ์อยู่หรือไม่",en:"Are you getting pregnant?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_4:{question:{th:"ท่านเกิดโดยการผ่าคลอดหรือไม่",en:"Were you born by caesaraen section?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_5:{question:{th:"ในวัยแรกเกิด (0-6 เดือน) ท่านรับประทานอาหารประเภทใดเป็นหลัก",en:"What was your main food in your infant age (0-6 months)?"},type:"radio",required:!0,choices:[{label:{th:"น้ำนมแม่",en:"breast milk"},value:"น้ำนมแม่"},{label:{th:"อาหารสำหรับเด็กแรกเกิด/นมผง",en:"formulated milk"},value:"อาหารสำหรับเด็กแรกเกิด/นมผง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_6:{question:{th:"ท่านมีปัญหาเรื่องฟันผุ ปวดฟัน และเหงือกอักเสบบ่อยเพียงใด",en:"How often do you have tooth decay and gingivitis?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"ทุก 6 เดือน",en:"every 6 months"},value:"ทุก 6 เดือน"},{label:{th:"ทุก 1 ปี",en:"every year"},value:"ทุก 1 ปี"},{label:{th:"มากกว่า 1 ปี",en:"more than 1 year"},value:"มากกว่า 1 ปี"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_7:{question:{th:"ท่านรับประทานยาปฏิชีวนะ ครั้งล่าสุดเมื่อไหร่",en:"When was the last time you took antibiotics?"},type:"radio",required:!0,choices:[{label:{th:"ภายใน 1 เดือนที่ผ่านมา",en:"within a month"},value:"ภายใน 1 เดือนที่ผ่านมา"},{label:{th:"2-3 เดือน",en:"2-3 months ago"},value:"2-3 เดือน"},{label:{th:"4-6 เดือน",en:"4-6 months ago"},value:"4-6 เดือน"},{label:{th:"7 เดือน - 1 ปี",en:"7 months - 1 year ago"},value:"7 เดือน - 1 ปี"},{label:{th:"นานกว่า 1 ปี / ไม่เคย",en:"more than 1 year / never"},value:"นานกว่า 1 ปี / ไม่เคย"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"warning",description:{th:"คำเตือน: คุณรับประทานยาปฏิชีวนะ ภายใน 1 เดือนที่ผ่านมา ซึ่งอาจทำให้ความหลากหลายของจุลินทรีย์ลดลงและผลตรวจที่ได้ไม่สัมพันธ์กับภาวะปกติที่ควรจะเป็นของคุณ",en:"Warning: You took antibiotics within a month, which may reduce the diversity of bacteria and the result may not reflect your normal condition."}},q3_8:{question:{th:"ท่านถ่ายอุจจาระบ่อยเพียงใด",en:"How often do you poop?"},type:"radio",required:!0,choices:[{label:{th:"นานกว่า 2-3 วัน ครั้ง",en:"1 time in 2-3 days"},value:"นานกว่า 2-3 วัน ครั้ง"},{label:{th:"2-3 วันครั้ง",en:"2-3 days per time"},value:"2-3 วันครั้ง"},{label:{th:"ทุกวัน วันละ 1 ครั้ง",en:"once a day"},value:"ทุกวัน วันละ 1 ครั้ง"},{label:{th:"ทุกวัน มากกว่า 1 ครั้ง",en:"more than 1 times per day"},value:"ทุกวัน มากกว่า 1 ครั้ง"}],answer:null,descriptionType:"info",description:null},q3_9:{question:{th:"โดยปกติลักษณะอุจจาระของท่านเป็นแบบไหน",en:"What does your stool look like?"},type:"radio",required:!0,choices:[{label:{th:"อุจจาระมีลักษณะแยกกันเป็นก้อน ๆ คล้ายเมล็ดถั่ว (ชับถ่ายยาก)",en:"Seperate hard lumps"},image:"/images/stools/type_1.webp",value:"ประเภทที่ 1"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่เป็นก้อน พื้นผิวนูน ๆ ไม่เรียบ",en:"Lumpy and sausage like"},image:"/images/stools/type_2.webp",value:"ประเภทที่ 2"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่มีรอยแตกที่พื้นผิว",en:"A sausage shapre with cracks in the surface"},image:"/images/stools/type_3.webp",value:"ประเภทที่ 3"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก หรือ งู พื้นผิวเรียบและอ่อนนุ่ม",en:"Like a smooth, soft sausage or snake"},image:"/images/stools/type_4.webp",value:"ประเภทที่ 4"},{label:{th:"อุจจาระมีลักษณะเป็นก้อนนุ่ม แยกกันเป็นก้อน ๆ",en:"Soft blobs with clear-cut edges"},image:"/images/stools/type_5.webp",value:"ประเภทที่ 5"},{label:{th:"อุจจาระมีลักษณะอ่อน มีขอบหยัก หนาอ่อนนุ่ม",en:"Mushy consistency with ragged edges"},image:"/images/stools/type_6.webp",value:"ประเภทที่ 6"},{label:{th:"อุจจาระมีลักษณะเป็นน้ำ เหลว ไม่เป็นก้อน",en:"Liquid consistency with no solid pieces"},image:"/images/stools/type_7.webp",value:"ประเภทที่ 7"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}}];function _n(){const e=L(),s=L(qn),a=L({finish_p1:!1,finish_p2:!1,finish_p3:!1}),w=q(()=>{const o={};return s.value.forEach(r=>{for(const[f,c]of Object.entries(r))o[f]=c}),o});function h(o){const r={};return Object.entries(s.value[o]).forEach(([f,c])=>r[f]=c.answer),r}function u(o){Object.entries(w.value).forEach(([r,f])=>{const c=o[r],B=["tags","checkbox"].includes(f.type);f.answer=B&&c?c.split("|"):c})}async function _(o){const r={params:{hash_code:o}},f=await oe.get("/api/questionnaire/answer",r);return e.value=f.data.id,u(f.data),Object.entries(a.value).forEach(([c,B])=>{a.value[c]=f.data[c]}),f.data}return{id:e,questionnaires:s,listOfQuestions:w,finishState:a,getCurrentAnswersByPageIndex:h,getQuestionnaireAnswers:_}}const kn=L([{title:"qtn.label.section_1",subtitle:"qtn.sub_label.section_1",icon:"fa-solid fa-id-card-clip",isLink:!0},{title:"qtn.label.section_2",subtitle:"qtn.sub_label.section_2",icon:"fa-solid fa-flask",isLink:!0},{title:"qtn.label.section_3",subtitle:"qtn.sub_label.section_3",icon:"fa-solid fa-file-import",isLink:!0}]),xn={class:"tw-grid tw-grid-cols-1 xl:tw-grid-cols-3 tw-gap-6"},Tn={class:"xl:tw-order-last"},$n={class:"tw-border tw-rounded-lg tw-py-6"},Sn={class:"tw-col-span-2"},Cn={class:"tw-flex tw-justify-between"},Ln={class:"tw-text-center"},On={class:"tw-text-lg tw-font-medium tw-mb-3"},In={class:"tw-text-center"},Pn={class:"tw-text-lg tw-font-medium tw-mb-3"},Nn=W({__name:"Questionnaire",props:{customer:{type:Object,default:{...Ne},required:!0},hashCode:{type:String,required:!0}},setup(e){const s=e,{t:a,locale:w}=se(),h=Fe(),u=Ke(),{id:_,listOfQuestions:o,questionnaires:r,finishState:f,getCurrentAnswersByPageIndex:c,getQuestionnaireAnswers:B}=_n(),{isLoading:de,loadError:z,setLoading:me}=le(),N=L(!1),F=L(!1),Y=L(!0),ve=q(()=>{const t=r.value.findIndex(n=>Object.entries(n).filter(([i,l])=>I(l,i)).some(([i,l])=>{var v;return l.answer===null||!((v=l.answer)!=null&&v.length)}));return t===-1?1:t+1}),g=q(()=>parseInt(h.query.page)-1),K=q(()=>{let t=g.value,n=g.value+2;return t<1&&(t=null),n>r.value.length&&(n=null),{prev:t,next:n}}),he=q(()=>r.value[g.value]),T=q(()=>Object.values(f.value).every(t=>t));async function fe(){if(g.value===r.value.length-1)return N.value=!0;await Z(),R(),u.push({query:{...h.query,page:K.value.next}})}async function be(){T.value||await Z(),R(),u.push({query:{...h.query,page:1}}),F.value=!0}function ye(){u.push({name:"dashboard"})}function ge(t){u.push({query:{...h.query,page:t+1}})}async function we(){try{await B(s.hashCode),h.query.page||(h.meta.bypass=!0,u.replace({query:{...h.query,page:ve.value}}))}catch{Y.value=!1,z.value=a("error.getQuestionnaire")}finally{me(!1)}}we();const{isLoading:J,setLoading:G}=le(!1),qe=q(()=>xe()),_e=q(()=>T.value&&g.value!==r.value.length-1||!T.value),X=q(()=>g.value===r.value.length-1),ke=q(()=>{const t=Object.entries(o.value).filter(([i,l])=>!O(i)&&I(l,i)).length,n=Object.entries(o.value).filter(([i,l])=>{var v;return!O(i)&&I(l,i)&&(l.answer||((v=l.answer)==null?void 0:v.length))}).length;return T.value?100:Math.round(n/t*100)});function xe(t=void 0){var i;const n=r.value[t||t===0?t:g.value];for(const l in n){const v=n[l];if(I(v,l)&&(!v.answer||!((i=v.answer)!=null&&i.length)))return!1}return!0}async function Z(){try{G(!0);const t={questionnaire_id:_.value,page:g.value+1,answers:c(g.value)};await oe.put("/api/questionnaire/answer",t,Re()),f.value[`finish_p${g.value+1}`]=!0}catch(t){console.log(t)}finally{G(!1)}}const{setDirty:Te,clearDirty:R}=Ue();E(r.value,()=>T.value||Te());function $e(){R(),u.push({query:{...h.query,page:K.value.prev}})}E(g,()=>We());const ee=q(()=>({processes:kn.value,currentIndex:parseInt(h.query.page)-1})),Se=q(()=>r.value.map((n,i)=>Object.entries(n).filter(([v,k])=>I(k,v)).every(([v,k])=>{var A;return k.answer!==null&&((A=k.answer)==null?void 0:A.length)})?i:null).filter(n=>n!==null));function ne(t,n){return`${n.substring(1,n.length).replace("_",".")}. ${a("template",{th:t.th,en:t.en})}`}function Ce(t){return t.map(n=>({label:a("template",{th:n.label.th,en:n.label.en}),value:n.value,superscript:w.value==="en"?n.superscript:void 0,image:n.image}))}const Q=L("");function Le(t){const n=t.target,l=r.value[g.value][n.id].answer;Q.value&&!l.includes(Q.value)&&l.push(Q.value),Q.value=""}function Oe(t,n,i){const l=r.value[g.value][i];l.answer&&l.answer.splice(n,1)}function O(t){var i,l;if(!Y.value||T.value)return!0;const n=r.value[0].q1_8;switch(t){case"q1_9":const v=n.choices[n.choices.length-1].value;return!((i=n.answer)!=null&&i.includes(v));case"q1_10":return!((l=n.answer)!=null&&l.length);case"q3_3":return s.customer.gender==="male";default:return!1}}function I(t,n){switch(n){case"q1_9":case"q1_10":return!O(n);default:return t.required}}function Ie(t){switch(t){case"q1_1":return w.value==="en";case"q3_7":return r.value[2].q3_7.answer==="ภายใน 1 เดือนที่ผ่านมา"}}return E(s.customer,t=>{const n=r.value[2].q3_3;t.gender==="male"&&(n.answer="ไม่ใช่")}),E(r.value[0].q1_8,t=>{var v,k;const n=r.value[0].q1_9,i=t.choices[t.choices.length-1].value;(v=t.answer)!=null&&v.includes(i)||(n.answer=[]);const l=r.value[0].q1_10;(k=t.answer)!=null&&k.length||(l.answer="")}),(t,n)=>(m(),y("div",null,[$(Me,{title:p(a)("title.questionnaire"),bordered:""},{headerRight:S(()=>[T.value?(m(),P(p(ce),{key:0,severity:"success",class:"tw-capitalize"},{default:S(()=>[V(x(p(a)("success.completedQuestionnaire")),1)]),_:1})):C("",!0)]),default:S(()=>[p(de)?(m(),P(De,{key:0})):(m(),y(D,{key:1},[p(z)?(m(),P(p(Be),{key:0,severity:"error",closable:!1},{default:S(()=>[V(x(p(z)),1)]),_:1})):C("",!0),$(wn,{value:ke.value},null,8,["value"]),d("div",xn,[d("div",Tn,[d("div",$n,[$(dn,{events:ee.value.processes,passedEvents:Se.value,currentIndex:ee.value.currentIndex,onClick:ge},null,8,["events","passedEvents","currentIndex"])])]),d("div",Sn,[(m(!0),y(D,null,re(he.value,(i,l)=>{var v,k;return m(),y("div",{class:H([{"tw-rounded-lg tw-py-3 tw-cursor-not-allowed":O(l),"tw-bg-slate-100 tw-opacity-30":O(l)&&!T.value},"tw-px-3 tw-my-3"])},[i.type==="tags"?(m(),P(ae,{key:0,modelValue:Q.value,"onUpdate:modelValue":n[0]||(n[0]=A=>Q.value=A),type:"tags",id:l,label:ne(i.question,l),required:I(i,l),tags:i.answer||[],onOnPressEnter:Le,onOnTagRemove:Oe,disabled:O(l),class:"tw-mb-6"},null,8,["modelValue","id","label","required","tags","disabled"])):(m(),P(ae,{key:1,modelValue:i.answer,"onUpdate:modelValue":A=>i.answer=A,type:i.type,id:l,label:ne(i.question,l),options:Ce(i.choices),required:I(i,l),disabled:O(l),class:"tw-mb-6"},null,8,["modelValue","onUpdate:modelValue","type","id","label","options","required","disabled"])),Ie(l)?(m(),y("div",{key:2,class:H([{"tw-text-slate-500":i.descriptionType==="info","tw-text-rose-500 tw-border-rose-500":i.descriptionType==="warning"},"tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"])},x(p(a)("template",{th:(v=i.description)==null?void 0:v.th,en:(k=i.description)==null?void 0:k.en})),3)):C("",!0)],2)}),256))])]),d("div",Cn,[$(te,{rounded:"",id:"previous-qtn-page",label:p(a)("common.previous"),icon:"fa-solid fa-chevron-left",onClick:$e,disabled:K.value.prev===null,buttonType:"leftSlash",class:"c-btn-slate"},null,8,["label","disabled"]),_e.value?(m(),P(te,{key:0,rounded:"",id:"next-qtn-page",label:X.value?p(a)("action.submitQuestionnaire"):p(a)("common.next"),icon:X.value?"fa-solid fa-check":"fa-solid fa-chevron-right",onClick:fe,disabled:!qe.value||p(J),isLoading:p(J),buttonType:"rightSlash",class:"c-btn-pri"},null,8,["label","icon","disabled","isLoading"])):C("",!0)])],64))]),_:1},8,["title"]),$(ie,{visible:N.value,"onUpdate:visible":n[1]||(n[1]=i=>N.value=i),onConfirm:be,type:"warning",yesLabel:p(a)("common.submit"),noLabel:p(a)("common.cancel")},{default:S(()=>[d("div",Ln,[d("div",On,x(p(a)("instruction.confirmSubmitQuestionnaire[0]")),1),d("div",null,x(p(a)("instruction.confirmSubmitQuestionnaire[1]")),1)])]),_:1},8,["visible","yesLabel","noLabel"]),$(ie,{visible:F.value,"onUpdate:visible":n[2]||(n[2]=i=>F.value=i),type:"success",onClose:ye,noLabel:p(a)("common.leavePage"),onlyClose:""},{default:S(()=>[d("div",In,[d("div",Pn,x(p(a)("success.successSubmitQuestionnaire")),1)])]),_:1},8,["visible","noLabel"])]))}});export{Nn as _,ue as s};
//# sourceMappingURL=Questionnaire.vue_vue_type_script_setup_true_lang-d4d082e6.js.map
