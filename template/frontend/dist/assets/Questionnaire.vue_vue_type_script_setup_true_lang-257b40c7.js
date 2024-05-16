import{s as Ue}from"./message.esm-e82d7585.js";import{ag as J,at as ze,an as X,e as v,f as g,F as Y,k as he,ai as _,h as m,M as j,j as O,bD as Ne,bt as Fe,bE as Ke,bF as Me,D as T,ab as We,y as B,d as D,u as H,C as L,G as P,n as U,Q as fe,ao as Ye,t as x,i as u,c as k,a as S,b as G,aa as Ge,z as Je,m as Xe,w as V,P as Ze,a2 as ue,aL as en,a5 as ce,bh as nn,_ as pe}from"./index-0faa2b24.js";import{_ as tn}from"./LoadingScreen.vue_vue_type_script_setup_true_lang-501c89ee.js";import{_ as an}from"./Container.vue_vue_type_script_setup_true_lang-dfc6665d.js";import{_ as Z}from"./Dialog.vue_vue_type_script_setup_true_lang-995df689.js";import{u as sn,A as de}from"./error-f1fe962f.js";import{u as ln}from"./displayMessage-6dffe9c1.js";import{s as me}from"./screen-990c371f.js";import{u as ve}from"./loading-eee153e0.js";import{u as rn}from"./dirty-85d4c1ce.js";var on=`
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
`,un={root:function(r){var i=r.props;return["p-timeline p-component","p-timeline-"+i.align,"p-timeline-"+i.layout]},event:"p-timeline-event",opposite:"p-timeline-event-opposite",separator:"p-timeline-event-separator",marker:"p-timeline-event-marker",connector:"p-timeline-event-connector",content:"p-timeline-event-content"},cn=J.extend({name:"timeline",css:on,classes:un}),pn={name:"BaseTimeline",extends:X,props:{value:null,align:{mode:String,default:"left"},layout:{mode:String,default:"vertical"},dataKey:null},style:cn,provide:function(){return{$parentInstance:this}}},be={name:"Timeline",extends:pn,methods:{getKey:function(r,i){return this.dataKey?ze.resolveFieldData(r,this.dataKey):i},getPTOptions:function(r,i){return this.ptm(r,{context:{index:i,count:this.value.length}})}}};function dn(e,r,i,f,o,l){return v(),g("div",_({class:e.cx("root")},e.ptm("root"),{"data-pc-name":"timeline"}),[(v(!0),g(Y,null,he(e.value,function(b,n){return v(),g("div",_({key:l.getKey(b,n),class:e.cx("event")},l.getPTOptions("event",n)),[m("div",_({class:e.cx("opposite",{index:n})},l.getPTOptions("opposite",n)),[j(e.$slots,"opposite",{item:b,index:n})],16),m("div",_({class:e.cx("separator")},l.getPTOptions("separator",n)),[j(e.$slots,"marker",{item:b,index:n},function(){return[m("div",_({class:e.cx("marker")},l.getPTOptions("marker",n)),null,16)]}),n!==e.value.length-1?j(e.$slots,"connector",{key:0,item:b,index:n},function(){return[m("div",_({class:e.cx("connector")},l.getPTOptions("connector",n)),null,16)]}):O("",!0)],16),m("div",_({class:e.cx("content")},l.getPTOptions("content",n)),[j(e.$slots,"content",{item:b,index:n})],16)],16)}),128))],16)}be.render=dn;var mn=`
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
`,vn={root:function(r){var i=r.props,f=r.instance;return["p-inline-message p-component p-inline-message-"+i.severity,{"p-inline-message-icon-only":!f.$slots.default}]},icon:function(r){var i=r.props;return["p-inline-message-icon",i.icon]},text:"p-inline-message-text"},hn=J.extend({name:"inlinemessage",css:mn,classes:vn}),fn={name:"BaseInlineMessage",extends:X,props:{severity:{type:String,default:"error"},icon:{type:String,default:void 0}},style:hn,provide:function(){return{$parentInstance:this}}},ye={name:"InlineMessage",extends:fn,timeout:null,data:function(){return{visible:!0}},mounted:function(){var r=this;this.sticky||setTimeout(function(){r.visible=!1},this.life)},computed:{iconComponent:function(){return{info:Ne,success:Fe,warn:Ke,error:Me}[this.severity]}}};function bn(e,r,i,f,o,l){return v(),g("div",_({role:"alert","aria-live":"assertive","aria-atomic":"true",class:e.cx("root")},e.ptm("root")),[j(e.$slots,"icon",{},function(){return[(v(),T(We(e.icon?"span":l.iconComponent),_({class:e.cx("icon")},e.ptm("icon")),null,16,["class"]))]}),m("span",_({class:e.cx("text")},e.ptm("text")),[j(e.$slots,"default",{},function(){return[B(" ")]})],16)],16)}ye.render=bn;const yn={class:"tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center"},gn=["onClick"],wn=m("i",{class:"fa-solid fa-check"},null,-1),_n=[wn],qn=["onClick"],kn={class:"tw-text-slate-500 tw-text-xs"},xn=D({__name:"VerticalTimeline",props:{events:{type:Array,required:!0},passedEvents:{type:Array,default:[]},currentIndex:{type:Number,default:-1}},emits:["click"],setup(e,{emit:r}){const i=e,f=r,{t:o}=H();function l(c){return i.passedEvents.includes(c)}function b(c){return i.currentIndex===c}function n(c){i.events[c].isLink&&f("click",c)}return(c,w)=>(v(),g("div",null,[L(u(be),{value:e.events,class:"w-full"},{marker:P(h=>[m("div",yn,[m("div",{onClick:A=>n(h.index),class:U([{"tw-border-emerald-700 tw-animate-pulse":b(h.index),"tw-bg-emerald-500 tw-border-emerald-500 tw-text-white":l(h.index),"tw-bg-slate-200":!l(h.index),"tw-cursor-pointer":h.item.isLink},"sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"])},[fe(m("span",null,_n,512),[[Ye,l(h.index)]])],10,gn)])]),content:P(h=>[m("span",{onClick:A=>n(h.index),class:U({"tw-cursor-pointer tw-underline":h.item.isLink})},x(u(o)(h.item.title)||" "),11,qn),m("div",kn,x(u(o)(h.item.subtitle)||" "),1)]),_:1},8,["value"])]))}});var $n=`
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
`,Tn={root:function(r){var i=r.instance;return["p-progressbar p-component",{"p-progressbar-determinate":i.determinate,"p-progressbar-indeterminate":i.indeterminate}]},container:"p-progressbar-indeterminate-container",value:"p-progressbar-value p-progressbar-value-animate",label:"p-progressbar-label"},Sn=J.extend({name:"progressbar",css:$n,classes:Tn}),Cn={name:"BaseProgressBar",extends:X,props:{value:{type:Number,default:null},mode:{type:String,default:"determinate"},showValue:{type:Boolean,default:!0}},style:Sn,provide:function(){return{$parentInstance:this}}},ge={name:"ProgressBar",extends:Cn,computed:{progressStyle:function(){return{width:this.value+"%",display:"flex"}},indeterminate:function(){return this.mode==="indeterminate"},determinate:function(){return this.mode==="determinate"}}},Ln=["aria-valuenow"];function On(e,r,i,f,o,l){return v(),g("div",_({role:"progressbar",class:e.cx("root"),"aria-valuemin":"0","aria-valuenow":e.value,"aria-valuemax":"100"},e.ptm("root")),[l.determinate?(v(),g("div",_({key:0,class:e.cx("value"),style:l.progressStyle},e.ptm("value")),[e.value!=null&&e.value!==0&&e.showValue?(v(),g("div",_({key:0,class:e.cx("label")},e.ptm("label")),[j(e.$slots,"default",{},function(){return[B(x(e.value+"%"),1)]})],16)):O("",!0)],16)):O("",!0),l.indeterminate?(v(),g("div",_({key:1,class:e.cx("container")},e.ptm("container")),[m("div",_({class:e.cx("value")},e.ptm("value")),null,16)],16)):O("",!0)],16,Ln)}ge.render=On;const Pn={class:"tw-my-6"},Qn=D({__name:"ProgressBar",props:{value:{type:Number,default:-1}},setup(e){return(r,i)=>(v(),g("div",Pn,[L(u(ge),{value:e.value},null,8,["value"])]))}}),In={class:"tw-text-center"},jn={class:"tw-text-lg tw-font-medium tw-mb-3"},An=D({__name:"FinishQuestionnaireDialog",props:{confirming:{type:Boolean,default:!1}},emits:["confirm","update:confirming"],setup(e,{emit:r}){const i=e,f=r,{t:o}=H(),l=k({get(){return i.confirming},set(b){f("update:confirming",b)}});return(b,n)=>(v(),T(Z,{visible:l.value,"onUpdate:visible":n[0]||(n[0]=c=>l.value=c),onConfirm:n[1]||(n[1]=c=>f("confirm")),type:"warn",yesLabel:u(o)("common.submit"),noLabel:u(o)("common.cancel")},{default:P(()=>[m("div",In,[m("div",jn,x(u(o)("instruction.confirmSubmitQuestionnaire[0]")),1),m("div",null,x(u(o)("instruction.confirmSubmitQuestionnaire[1]")),1)])]),_:1},8,["visible","yesLabel","noLabel"]))}}),En={class:"tw-text-center"},Bn={class:"tw-text-lg tw-font-medium tw-mb-3"},Dn=D({__name:"SuccessQuestionnaireDialog",props:{success:{type:Boolean,default:!1}},emits:["close","update:success"],setup(e,{emit:r}){const i=e,f=r,{t:o}=H(),l=k({get(){return i.success},set(b){f("update:success",b)}});return(b,n)=>(v(),T(Z,{visible:l.value,"onUpdate:visible":n[0]||(n[0]=c=>l.value=c),type:"success",onClose:n[1]||(n[1]=c=>f("close")),noLabel:u(o)("common.leavePage"),onlyClose:""},{default:P(()=>[m("div",En,[m("div",Bn,x(u(o)("success.successSubmitQuestionnaire")),1)])]),_:1},8,["visible","noLabel"]))}}),Rn={class:"tw-text-center"},Vn={class:"tw-mb-3"},Hn={class:"tw-font-medium tw-text-tet-500"},Un=m("br",null,null,-1),zn=D({__name:"PrintQuestionnaireDialog",emits:["confirm"],setup(e,{expose:r,emit:i}){const f=i,{t:o}=H(),l=S(!1);return r({visible:l}),(b,n)=>(v(),T(Z,{visible:l.value,"onUpdate:visible":n[0]||(n[0]=c=>l.value=c),onConfirm:n[1]||(n[1]=c=>f("confirm")),type:"warn",yesLabel:u(o)("common.confirm"),noLabel:u(o)("common.cancel")},{default:P(()=>[m("div",Rn,[m("div",Vn,x(u(o)("instruction.printQuestionnaire[0]")),1),m("div",Hn,[B(x(u(o)("instruction.printQuestionnaire[1]")),1),Un,B(" "+x(u(o)("instruction.printQuestionnaire[2]")),1)])])]),_:1},8,["visible","yesLabel","noLabel"]))}}),Nn=[{q1_1:{question:{th:"ท่านเลือกรับประทานอาหารประเภทใดเป็นหลัก (เลือกตอบได้เพียง 1 ข้อ)",en:"What is your main food? (select only 1 choice)"},type:"radio",required:!0,choices:[{label:{th:"ผักและผลไม้",en:"vegetables and fruits"},value:"ผักและผลไม้"},{label:{th:"เนื้อสัตว์",en:"meat"},value:"เนื้อสัตว์"},{label:{th:"อาหารทะเล",en:"seafood"},value:"อาหารทะเล"},{label:{th:"อาหารเจ",en:"strict vegetarian food (j-food)"},value:"อาหารเจ",superscript:!0},{label:{th:"อาหารมังสวิรัติ",en:"vegetarian food"},value:"อาหารมังสวิรัติ"},{label:{th:"อาหารประเภทแป้ง (เช่น ข้าว ก๋วยเตี๋ยว และขนมปัง)",en:"carbohydrates (e.g. rice, noodle, and bread)"},value:"อาหารประเภทแป้ง"},{label:{th:"อาหารคีโต (คือ ลดคาร์โบไฮเดรตลงเหลือไม่เกิน 50 กรัมต่อวัน และเพิ่มปริมาณโปรตีนและไขมัน)",en:"keto food"},value:"อาหารคีโต"}],answer:null,descriptionType:"info",description:{th:"",en:"(1) vegetarian food (j-food): abtrain from the comsumption of animal-related diet and vegetables that have a strong flavor, such as garlic, red onions, green onions, chinese chives and parsley."}},q1_2:{question:{th:"ท่านรับประทานอาหารที่มีส่วนผสมของ นม เนย และชีส บ่อยเพียงใด เช่น ไอศครีม คุกกี้ ขนมปังบิสกิต ขนมปังกรอบ",en:"How often do you have food containing cow milk, butter, and cheese? (e.g., ice cream, cookies, biscuits, crackers)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_3:{question:{th:"ท่านรับประทานขนมขบเคี้ยวบ่อยเพียงใด",en:"How often do you have snacks?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_4:{question:{th:"ท่านรับประทานของหวานบ่อยเพียงใด เช่น ขนมไทย ลูกอม",en:"How often do you have sweets (e.g., Thai dessert, candy)?"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_5:{question:{th:"ท่านรับประทานอาหารสำเร็จรูปและเนื้อสัตว์แปรรูปบ่อยเพียงใด เช่น บะหมี่กึ่งสำเร็จรูป ไส้กรอก กุนเชียง หมูยอ ปูอัด ลูกชิ้น",en:"How often do you have instant food and processed meat? (e.g., instant noodle, sausage, Chinese fat sausage, Vietnamese sausage, crab stick, meat ball)"},type:"radio",required:!0,choices:[{label:{th:"ไม่รับประทาน",en:"never"},value:"ไม่รับประทาน"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_6:{question:{th:"ในแต่ละวัน ท่านดื่มน้ำมากแค่ไหน",en:"How much water do you drink in a day?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 แก้ว",en:"less than 5 glasses"},value:"น้อยกว่า 5 แก้ว"},{label:{th:"ประมาณ 5 แก้ว",en:"about 5 glasses"},value:"ประมาณ 5 แก้ว"},{label:{th:"ประมาณ 6 แก้ว",en:"about 6 glasses"},value:"ประมาณ 6 แก้ว"},{label:{th:"ประมาณ 8 แก้ว",en:"about 8 glasses"},value:"ประมาณ 8 แก้ว"},{label:{th:"มากกว่า 8 แก้ว",en:"more than 8 glasses"},value:"มากกว่า 8 แก้ว"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_7:{question:{th:"ท่านดื่มเครื่องดื่มที่มีน้ำตาลเป็นส่วนผสมบ่อยเพียงใด เช่น น้ำอัดลม น้ำผลไม้ ชานมไข่มุก กาแฟเย็น ชาเย็น",en:"How often do you have sugary drinks? (e.g., soft drink, juice, bubble milk tea, iced coffee, iced tea)"},type:"radio",required:!0,choices:[{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q1_8:{question:{th:"ท่านรับประทานอาหารโปรไบโอติกส์ประเภทใดบ้าง (กรุณาข้ามข้อนี้ไป หากท่านไม่ได้รับประทาน)",en:"What kind of probiotics do you take? (Skip this question if you do not take)"},type:"checkbox",required:!1,choices:[{label:{th:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด",en:"Probiotic instant powder/capsule"},value:"โปรไบโอติกส์สำเร็จรูป เช่น ผง เม็ด"},{label:{th:"กิมจิ",en:"Kimchi"},value:"กิมจิ"},{label:{th:"ชาหมัก",en:"Kombucha"},value:"ชาหมัก"},{label:{th:"โยเกิร์ต",en:"Yogurt"},value:"โยเกิร์ต"},{label:{th:"คีเฟอร์",en:"Kefir"},value:"คีเฟอร์"},{label:{th:"ผักดอง",en:"Pickles"},value:"ผักดอง"},{label:{th:"เทมเป",en:"Tempeh"},value:"เทมเป"},{label:{th:"นัตโตะ",en:"Nutto"},value:"นัตโตะ"},{label:{th:"อื่น ๆ โปรดระบุ ....",en:"others please specify ..."},value:"อื่น ๆ โปรดระบุ ...."}],answer:[],descriptionType:"info",description:null},q1_9:{question:{th:'โปรดระบุชื่ออาหารโปรไบโอติกส์ (กรณีที่ตอบ ""อื่น ๆ"" ในข้อ 1.8)',en:'Please specify probiotics that you take (Answer if you select "others" in 1.8)'},type:"tags",required:!1,choices:[],answer:[],descriptionType:"info",description:null},q1_10:{question:{th:'ท่านรับประทานอาหารโปรไบโอติกส์บ่อยเพียงใด (กรณีที่ตอบ ""ท่านรับประทานอาหารโปรไบโอติกส์"" ในข้อ 1.8)',en:"How often do you have probiotic food? (Answer if you take probiotics, e.g., Kimchi, Kombucha, Yogurt, etc. in 1.8)"},type:"radio",required:!1,choices:[{label:{th:"น้อยกว่า 1 ครั้งต่อสัปดาห์",en:"less than once per week"},value:"น้อยกว่า 1 ครั้งต่อสัปดาห์"},{label:{th:"1-2 ครั้งต่อสัปดาห์",en:"1-2 times per week"},value:"1-2 ครั้งต่อสัปดาห์"},{label:{th:"3-5 ครั้งต่อสัปดาห์",en:"3-5 times per week"},value:"3-5 ครั้งต่อสัปดาห์"},{label:{th:"6-7 ครั้งต่อสัปดาห์",en:"6-7 times per week"},value:"6-7 ครั้งต่อสัปดาห์"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q2_1:{question:{th:"ท่านนอนวันละกี่ชั่วโมงโดยเฉลี่ย",en:"How many hours a day do you sleep on average?"},type:"radio",required:!0,choices:[{label:{th:"น้อยกว่า 5 ชั่วโมง",en:"less than 5 hours"},value:"น้อยกว่า 5 ชั่วโมง"},{label:{th:"5-6 ชั่วโมง",en:"5-6 hours"},value:"5-6 ชั่วโมง"},{label:{th:"6-7 ชั่วโมง",en:"6-7 hours"},value:"6-7 ชั่วโมง"},{label:{th:"7-8 ชั่วโมง",en:"7-8 hours"},value:"7-8 ชั่วโมง"},{label:{th:"มากกว่า 8 ชั่วโมง",en:"more than 8 hours"},value:"มากกว่า 8 ชั่วโมง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_2:{question:{th:"ท่านออกกำลังกายบ่อยแค่ไหน",en:"How often do you exercise?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย",en:"never"},value:"ไม่เคย"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_3:{question:{th:"ท่านรู้สึกเครียดหรือวิตกกังวลบ่อยเพียงใด",en:"How often do you feel stressed or anxious?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"}],answer:null,descriptionType:"info",description:null},q2_4:{question:{th:"ท่านสูบบุหรี่บ่อยเพียงใด",en:"How often do you smoke?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ เลิกไปแล้ว",en:"never or quitted"},value:"ไม่เคย หรือ เลิกไปแล้ว"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q2_5:{question:{th:"ท่านดื่มเครื่องดื่มที่มีแอลกอฮอล์เป็นส่วนผสมบ่อยเพียงใด",en:"How often do you drink alcoholic beverage?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)",en:"rarely (a few times per month)"},value:"น้อยครั้ง (ไม่กี่ครั้งต่อเดือน)"},{label:{th:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)",en:"sometimes (1-2 times per week)"},value:"บางครั้ง (1-2 ครั้งต่อสัปดาห์)"},{label:{th:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)",en:"usually (3-5 times per week)"},value:"สม่ำเสมอ (3-5 ครั้งต่อสัปดาห์)"},{label:{th:"เป็นประจำทุกวัน",en:"everyday"},value:"เป็นประจำทุกวัน"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}},{q3_1:{question:{th:"ท่านมีอาการแพ้แลคโตส (Lactose) หรือไม่",en:"Are you lactose intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_2:{question:{th:"ท่านมีอาการแพ้กลูเตน (Gluten) หรือไม่",en:"Are you gluten intolerant?"},type:"radio",required:!0,choices:[{label:{th:"มี",en:"yes"},value:"มี"},{label:{th:"ไม่มี",en:"no"},value:"ไม่มี"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_3:{question:{th:"ท่านกำลังตั้งครรภ์อยู่หรือไม่",en:"Are you getting pregnant?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_4:{question:{th:"ท่านเกิดโดยการผ่าคลอดหรือไม่",en:"Were you born by caesaraen section?"},type:"radio",required:!0,choices:[{label:{th:"ใช่",en:"yes"},value:"ใช่"},{label:{th:"ไม่ใช่",en:"no"},value:"ไม่ใช่"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_5:{question:{th:"ในวัยแรกเกิด (0-6 เดือน) ท่านรับประทานอาหารประเภทใดเป็นหลัก",en:"What was your main food in your infant age (0-6 months)?"},type:"radio",required:!0,choices:[{label:{th:"น้ำนมแม่",en:"breast milk"},value:"น้ำนมแม่"},{label:{th:"อาหารสำหรับเด็กแรกเกิด/นมผง",en:"formulated milk"},value:"อาหารสำหรับเด็กแรกเกิด/นมผง"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_6:{question:{th:"ท่านมีปัญหาเรื่องฟันผุ ปวดฟัน และเหงือกอักเสบบ่อยเพียงใด",en:"How often do you have tooth decay and gingivitis?"},type:"radio",required:!0,choices:[{label:{th:"ไม่เคย หรือ น้อยมาก",en:"never or rarely"},value:"ไม่เคย หรือ น้อยมาก"},{label:{th:"ทุก 6 เดือน",en:"every 6 months"},value:"ทุก 6 เดือน"},{label:{th:"ทุก 1 ปี",en:"every year"},value:"ทุก 1 ปี"},{label:{th:"มากกว่า 1 ปี",en:"more than 1 year"},value:"มากกว่า 1 ปี"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null},q3_7:{question:{th:"ท่านรับประทานยาปฏิชีวนะ ครั้งล่าสุดเมื่อไหร่",en:"When was the last time you took antibiotics?"},type:"radio",required:!0,choices:[{label:{th:"ภายใน 1 เดือนที่ผ่านมา",en:"within a month"},value:"ภายใน 1 เดือนที่ผ่านมา"},{label:{th:"2-3 เดือน",en:"2-3 months ago"},value:"2-3 เดือน"},{label:{th:"4-6 เดือน",en:"4-6 months ago"},value:"4-6 เดือน"},{label:{th:"7 เดือน - 1 ปี",en:"7 months - 1 year ago"},value:"7 เดือน - 1 ปี"},{label:{th:"นานกว่า 1 ปี / ไม่เคย",en:"more than 1 year / never"},value:"นานกว่า 1 ปี / ไม่เคย"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"warning",description:{th:"คำเตือน: คุณรับประทานยาปฏิชีวนะ ภายใน 1 เดือนที่ผ่านมา ซึ่งอาจทำให้ความหลากหลายของจุลินทรีย์ลดลงและผลตรวจที่ได้ไม่สัมพันธ์กับภาวะปกติที่ควรจะเป็นของคุณ",en:"Warning: You took antibiotics within a month, which may reduce the diversity of bacteria and the result may not reflect your normal condition."}},q3_8:{question:{th:"ท่านถ่ายอุจจาระบ่อยเพียงใด",en:"How often do you poop?"},type:"radio",required:!0,choices:[{label:{th:"นานกว่า 2-3 วัน ครั้ง",en:"1 time in 2-3 days"},value:"นานกว่า 2-3 วัน ครั้ง"},{label:{th:"2-3 วันครั้ง",en:"2-3 days per time"},value:"2-3 วันครั้ง"},{label:{th:"ทุกวัน วันละ 1 ครั้ง",en:"once a day"},value:"ทุกวัน วันละ 1 ครั้ง"},{label:{th:"ทุกวัน มากกว่า 1 ครั้ง",en:"more than 1 times per day"},value:"ทุกวัน มากกว่า 1 ครั้ง"}],answer:null,descriptionType:"info",description:null},q3_9:{question:{th:"โดยปกติลักษณะอุจจาระของท่านเป็นแบบไหน",en:"What does your stool look like?"},type:"radio",required:!0,choices:[{label:{th:"อุจจาระมีลักษณะแยกกันเป็นก้อน ๆ คล้ายเมล็ดถั่ว (ชับถ่ายยาก)",en:"Seperate hard lumps"},image:"/images/stools/type_1.webp",value:"ประเภทที่ 1"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่เป็นก้อน พื้นผิวนูน ๆ ไม่เรียบ",en:"Lumpy and sausage like"},image:"/images/stools/type_2.webp",value:"ประเภทที่ 2"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก แต่มีรอยแตกที่พื้นผิว",en:"A sausage shapre with cracks in the surface"},image:"/images/stools/type_3.webp",value:"ประเภทที่ 3"},{label:{th:"อุจจาระมีลักษณะคล้ายไส้กรอก หรือ งู พื้นผิวเรียบและอ่อนนุ่ม",en:"Like a smooth, soft sausage or snake"},image:"/images/stools/type_4.webp",value:"ประเภทที่ 4"},{label:{th:"อุจจาระมีลักษณะเป็นก้อนนุ่ม แยกกันเป็นก้อน ๆ",en:"Soft blobs with clear-cut edges"},image:"/images/stools/type_5.webp",value:"ประเภทที่ 5"},{label:{th:"อุจจาระมีลักษณะอ่อน มีขอบหยัก หนาอ่อนนุ่ม",en:"Mushy consistency with ragged edges"},image:"/images/stools/type_6.webp",value:"ประเภทที่ 6"},{label:{th:"อุจจาระมีลักษณะเป็นน้ำ เหลว ไม่เป็นก้อน",en:"Liquid consistency with no solid pieces"},image:"/images/stools/type_7.webp",value:"ประเภทที่ 7"},{label:{th:"ไม่สามารถระบุได้",en:"cannot specify"},value:"ไม่สามารถระบุได้"},{label:{th:"ไม่ต้องการตอบ",en:"prefer not to answer"},value:"ไม่ต้องการตอบ"}],answer:null,descriptionType:"info",description:null}}];function Fn(){const e=S(),r=S(Nn),i=S({finish_p1:!1,finish_p2:!1,finish_p3:!1,finished_questionnaire:!1}),f=k(()=>{const n={};return r.value.forEach(c=>{for(const[w,h]of Object.entries(c))n[w]=h}),n});function o(n){const c={};return Object.entries(r.value[n]).forEach(([w,h])=>c[w]=h.answer),c}function l(n){Object.entries(f.value).forEach(([c,w])=>{const h=n[c],A=["tags","checkbox"].includes(w.type);w.answer=A&&h?h.split("|"):h})}async function b(n){const c={params:{hash_code:n}},w=await G.get("/api/questionnaire/answer",c);return e.value=w.data.id,l(w.data),Object.entries(i.value).forEach(([h,A])=>{i.value[h]=w.data[h]}),i.value.finished_questionnaire=w.data.finished_questionnaire,w.data}return{id:e,questionnaires:r,listOfQuestions:f,finishState:i,getCurrentAnswersByPageIndex:o,getQuestionnaireAnswers:b}}const Kn=S([{title:"qtn.label.section_1",subtitle:"qtn.sub_label.section_1",icon:"fa-solid fa-id-card-clip",isLink:!0},{title:"qtn.label.section_2",subtitle:"qtn.sub_label.section_2",icon:"fa-solid fa-flask",isLink:!0},{title:"qtn.label.section_3",subtitle:"qtn.sub_label.section_3",icon:"fa-solid fa-file-import",isLink:!0}]),Mn={class:"tw-flex tw-items-center tw-gap-2"},Wn=m("i",{class:"fa-solid fa-print"},null,-1),Yn=[Wn],Gn={class:"tw-grid tw-grid-cols-1 xl:tw-grid-cols-3 tw-gap-6"},Jn={class:"xl:tw-order-last"},Xn={class:"tw-border tw-rounded-lg tw-py-6"},Zn={class:"tw-col-span-2"},et={class:"tw-flex tw-justify-between"},pt=D({inheritAttrs:!1,__name:"Questionnaire",props:{customer:{type:Object,default:{...Ge},required:!0},hashCode:{type:String,required:!0}},setup(e){const r=e,{t:i,locale:f}=H(),o=Je(),l=Xe(),{getResponseErrorMessage:b}=sn(),{displayMessage:n}=ln(),c=S();function w(){c.value.visible=!0}async function h(){try{n.value.isShown=!1;const t=await G.get("/api/questionnaire/file",ue({responseType:"blob"})),a=window.URL.createObjectURL(new Blob([t.data])),p=document.createElement("a");p.href=a,p.setAttribute("download","mg_b2b_questionnaire.pdf"),document.body.appendChild(p),p.click(),window.URL.revokeObjectURL(a),c.value.visible=!1}catch(t){if(console.error(t),n.value.severity="error",t instanceof de){const a=b(t);n.value.message=a.message}else t instanceof Error?n.value.message=t.message:n.value.message=i("error.unknown");n.value.isShown=!0}}const{id:A,listOfQuestions:ee,questionnaires:y,finishState:ne,getCurrentAnswersByPageIndex:we,getQuestionnaireAnswers:_e}=Fn(),{isLoading:qe,setLoading:ke}=ve(),z=S(!1),N=S(!1),te=S(!0),xe=k(()=>{const t=y.value.findIndex(a=>Object.entries(a).filter(([p,s])=>I(s,p)).some(([p,s])=>{var d;return s.answer===null||!((d=s.answer)!=null&&d.length)}));return t===-1?1:t+1}),q=k(()=>parseInt(o.query.page)-1),F=k(()=>{let t=q.value,a=q.value+2;return t<1&&(t=null),a>y.value.length&&(a=null),{prev:t,next:a}}),$e=k(()=>y.value[q.value]),C=k(()=>Object.values(ne.value).every(t=>t));async function Te(){if(q.value===y.value.length-1)return z.value=!0;await se()&&(M(),l.push({query:{...o.query,page:F.value.next}}))}async function Se(){let t;C.value||(t=await se()),t&&(M(),l.push({query:{...o.query,page:1}}),N.value=!0)}function Ce(){l.push({name:"kits"})}function Le(t){l.push({query:{...o.query,page:t+1}})}async function Oe(){try{n.value.isShown=!1,await _e(r.hashCode),o.query.page||(o.meta.bypass=!0,l.replace({query:{...o.query,page:xe.value}})),oe()}catch{te.value=!1,n.value.severity="error",n.value.message=i("error.getQuestionnaire"),n.value.isShown=!0}finally{ke(!1)}}V(()=>q.value,()=>n.value.isShown=!1),Oe();const{isLoading:K,setLoading:ae}=ve(!1),Pe=k(()=>je()),Qe=k(()=>C.value&&q.value!==y.value.length-1||!C.value),ie=k(()=>q.value===y.value.length-1),Ie=k(()=>{const t=Object.entries(ee.value).filter(([p,s])=>!Q(p)&&I(s,p)).length,a=Object.entries(ee.value).filter(([p,s])=>{var d;return!Q(p)&&I(s,p)&&(s.answer||((d=s.answer)==null?void 0:d.length))}).length;return C.value?100:Math.round(a/t*100)});function je(t=void 0){var p;const a=y.value[t||t===0?t:q.value];for(const s in a){const d=a[s];if(I(d,s)&&(!d.answer||!((p=d.answer)!=null&&p.length)))return!1}return!0}async function se(){try{if(n.value.isShown=!1,K.value)return;ae(!0);const t={questionnaire_id:A.value,page:q.value+1,answers:we(q.value)};return await G.put("/api/questionnaire/answer",t,ue()),ne.value[`finish_p${q.value+1}`]=!0,!0}catch(t){if(console.error(t),n.value.severity="error",t instanceof de){const a=b(t);n.value.message=a.message}else n.value.message=i("error.unknown");n.value.isShown=!0,me()}finally{ae(!1)}}const{setDirty:Ae,clearDirty:M}=rn();V(y.value,()=>C.value||Ae());function Ee(){M(),l.push({query:{...o.query,page:F.value.prev}})}V(()=>q.value,async()=>{await nn(),me()});const le=k(()=>({processes:Kn.value,currentIndex:parseInt(o.query.page)-1})),Be=k(()=>y.value.map((a,p)=>Object.entries(a).filter(([d,$])=>I($,d)).every(([d,$])=>{var R;return $.answer!==null&&((R=$.answer)==null?void 0:R.length)})?p:null).filter(a=>a!==null));function re(t,a){return`${a.substring(1,a.length).replace("_",".")}. ${i("template",{th:t.th,en:t.en})}`}function De(t){return t.map(a=>({label:i("template",{th:a.label.th,en:a.label.en}),value:a.value,superscript:f.value==="en"?a.superscript:void 0,image:a.image}))}const E=S("");function Re(t){const a=t.target,s=y.value[q.value][a.id].answer;E.value&&!s.includes(E.value)&&s.push(E.value),E.value=""}function Ve(t,a,p){const s=y.value[q.value][p];s.answer&&s.answer.splice(a,1)}function Q(t){var p,s;if(!te.value||C.value)return!0;const a=y.value[0].q1_8;switch(t){case"q1_9":const d=a.choices[a.choices.length-1].value;return!((p=a.answer)!=null&&p.includes(d));case"q1_10":return!((s=a.answer)!=null&&s.length);case"q3_3":return r.customer.gender==="male";default:return!1}}function I(t,a){switch(a){case"q1_9":case"q1_10":return!Q(a);default:return t.required}}function He(t){switch(t){case"q1_1":return f.value==="en";case"q3_7":return y.value[2].q3_7.answer==="ภายใน 1 เดือนที่ผ่านมา"}}function oe(){const t=y.value[2].q3_3;r.customer.gender==="male"&&(t.answer="ไม่ใช่")}return V(r.customer,()=>oe()),V(y.value[0].q1_8,t=>{var d,$;const a=y.value[0].q1_9,p=t.choices[t.choices.length-1].value;(d=t.answer)!=null&&d.includes(p)||(a.answer=[]);const s=y.value[0].q1_10;($=t.answer)!=null&&$.length||(s.answer="")}),(t,a)=>{const p=Ze("tooltip");return v(),g("div",null,[L(an,{title:u(i)("title.questionnaire"),bordered:""},{headerRight:P(()=>[m("div",Mn,[C.value?O("",!0):fe((v(),g("button",{key:0,onClick:w,class:"c-btn-square c-btn-slate tw-rounded-full"},Yn)),[[p,u(i)("action.printQtn"),"left"]]),C.value?(v(),T(u(ye),{key:1,severity:"success"},{default:P(()=>[B(x(u(en)(u(i)("success.completedQuestionnaire"))),1)]),_:1})):O("",!0)])]),default:P(()=>[u(qe)?(v(),T(tn,{key:0})):(v(),g(Y,{key:1},[u(n).isShown?(v(),T(u(Ue),{key:0,severity:u(n).severity,closable:!1},{default:P(()=>[B(x(u(n).message),1)]),_:1},8,["severity"])):O("",!0),L(Qn,{value:Ie.value},null,8,["value"]),m("div",Gn,[m("div",Jn,[m("div",Xn,[L(xn,{events:le.value.processes,passedEvents:Be.value,currentIndex:le.value.currentIndex,onClick:Le},null,8,["events","passedEvents","currentIndex"])])]),m("div",Zn,[(v(!0),g(Y,null,he($e.value,(s,d)=>{var $,R;return v(),g("div",{class:U([{"tw-rounded-lg tw-py-3 tw-cursor-not-allowed":Q(d),"tw-bg-slate-100 tw-opacity-30":Q(d)&&!C.value},"tw-px-3 tw-my-3"])},[s.type==="tags"?(v(),T(pe,{key:0,modelValue:E.value,"onUpdate:modelValue":a[0]||(a[0]=W=>E.value=W),type:"tags",id:d,label:re(s.question,d),required:I(s,d),tags:s.answer||[],onOnPressEnter:Re,onOnTagRemove:Ve,disabled:Q(d),class:"tw-mb-6"},null,8,["modelValue","id","label","required","tags","disabled"])):(v(),T(pe,{key:1,modelValue:s.answer,"onUpdate:modelValue":W=>s.answer=W,type:s.type,id:d,label:re(s.question,d),options:De(s.choices),required:I(s,d),disabled:Q(d),class:"tw-mb-6"},null,8,["modelValue","onUpdate:modelValue","type","id","label","options","required","disabled"])),He(d)?(v(),g("div",{key:2,class:U([{"tw-text-slate-500":s.descriptionType==="info","tw-text-rose-500 tw-border-rose-500":s.descriptionType==="warning"},"tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"])},x(u(i)("template",{th:($=s.description)==null?void 0:$.th,en:(R=s.description)==null?void 0:R.en})),3)):O("",!0)],2)}),256))])]),m("div",et,[L(ce,{rounded:"",id:"previous-qtn-page",label:u(i)("common.previous"),icon:"fa-solid fa-chevron-left",onClick:Ee,disabled:F.value.prev===null,buttonType:"leftSlash",class:"c-btn-slate"},null,8,["label","disabled"]),Qe.value?(v(),T(ce,{key:0,rounded:"",id:"next-qtn-page",label:ie.value?u(i)("action.submitQuestionnaire"):u(i)("common.next"),icon:ie.value?"fa-solid fa-check":"fa-solid fa-chevron-right",onClick:Te,disabled:!Pe.value||u(K),isLoading:u(K),buttonType:"rightSlash",class:"c-btn-pri"},null,8,["label","icon","disabled","isLoading"])):O("",!0)])],64))]),_:1},8,["title"]),L(An,{confirming:z.value,"onUpdate:confirming":a[1]||(a[1]=s=>z.value=s),onConfirm:Se},null,8,["confirming"]),L(Dn,{success:N.value,"onUpdate:success":a[2]||(a[2]=s=>N.value=s),onClose:Ce},null,8,["success"]),L(zn,{ref_key:"printQuestionnaireDialog",ref:c,onConfirm:h},null,512)])}}});export{pt as _,be as s};
//# sourceMappingURL=Questionnaire.vue_vue_type_script_setup_true_lang-257b40c7.js.map
