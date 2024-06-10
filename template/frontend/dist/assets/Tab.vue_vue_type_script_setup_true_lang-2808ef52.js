import{al as E,am as B,an as c,ao as d,ar as L,aL as j,aq as N,as as K,R as V,e as l,f as p,h as b,S as y,Q as A,E as v,ae as m,j as h,F as w,k as x,t as H,at as F,d as W,u as R,H as k,i as I,n as C}from"./index-fb8fb10c.js";var z=`
@layer primevue {
    .p-tabview-nav-container {
        position: relative;
    }

    .p-tabview-scrollable .p-tabview-nav-container {
        overflow: hidden;
    }

    .p-tabview-nav-content {
        overflow-x: auto;
        overflow-y: hidden;
        scroll-behavior: smooth;
        scrollbar-width: none;
        overscroll-behavior: contain auto;
    }

    .p-tabview-nav {
        display: flex;
        margin: 0;
        padding: 0;
        list-style-type: none;
        flex: 1 1 auto;
    }

    .p-tabview-header-action {
        cursor: pointer;
        user-select: none;
        display: flex;
        align-items: center;
        position: relative;
        text-decoration: none;
        overflow: hidden;
    }

    .p-tabview-ink-bar {
        display: none;
        z-index: 1;
    }

    .p-tabview-header-action:focus {
        z-index: 1;
    }

    .p-tabview-title {
        line-height: 1;
        white-space: nowrap;
    }

    .p-tabview-nav-btn {
        position: absolute;
        top: 0;
        z-index: 2;
        height: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .p-tabview-nav-prev {
        left: 0;
    }

    .p-tabview-nav-next {
        right: 0;
    }

    .p-tabview-nav-content::-webkit-scrollbar {
        display: none;
    }
}
`,$={root:function(e){var n=e.props;return["p-tabview p-component",{"p-tabview-scrollable":n.scrollable}]},navContainer:"p-tabview-nav-container",previousButton:"p-tabview-nav-prev p-tabview-nav-btn p-link",navContent:"p-tabview-nav-content",nav:"p-tabview-nav",tab:{header:function(e){var n=e.instance,a=e.tab,i=e.index;return["p-tabview-header",n.getTabProp(a,"headerClass"),{"p-highlight":n.d_activeIndex===i,"p-disabled":n.getTabProp(a,"disabled")}]},headerAction:"p-tabview-nav-link p-tabview-header-action",headerTitle:"p-tabview-title",content:function(e){var n=e.instance,a=e.tab;return["p-tabview-panel",n.getTabProp(a,"contentClass")]}},inkbar:"p-tabview-ink-bar",nextButton:"p-tabview-nav-next p-tabview-nav-btn p-link",panelContainer:"p-tabview-panels"},U=E.extend({name:"tabview",css:z,classes:$}),q={name:"BaseTabView",extends:K,props:{activeIndex:{type:Number,default:0},lazy:{type:Boolean,default:!1},scrollable:{type:Boolean,default:!1},tabindex:{type:Number,default:0},selectOnFocus:{type:Boolean,default:!1},previousButtonProps:{type:null,default:null},nextButtonProps:{type:null,default:null},prevIcon:{type:String,default:void 0},nextIcon:{type:String,default:void 0}},style:U,provide:function(){return{$parentInstance:this}}},D={name:"TabView",extends:q,emits:["update:activeIndex","tab-change","tab-click"],data:function(){return{id:this.$attrs.id,d_activeIndex:this.activeIndex,isPrevButtonDisabled:!0,isNextButtonDisabled:!1}},watch:{"$attrs.id":function(e){this.id=e||B()},activeIndex:function(e){this.d_activeIndex=e,this.scrollInView({index:e})}},mounted:function(){this.id=this.id||B(),this.updateInkBar(),this.scrollable&&this.updateButtonState()},updated:function(){this.updateInkBar()},methods:{isTabPanel:function(e){return e.type.name==="TabPanel"},isTabActive:function(e){return this.d_activeIndex===e},getTabProp:function(e,n){return e.props?e.props[n]:void 0},getKey:function(e,n){return this.getTabProp(e,"header")||n},getTabHeaderActionId:function(e){return"".concat(this.id,"_").concat(e,"_header_action")},getTabContentId:function(e){return"".concat(this.id,"_").concat(e,"_content")},getTabPT:function(e,n,a){var i=this.tabs.length,r={props:e.props,parent:{props:this.$props,state:this.$data},context:{index:a,count:i,first:a===0,last:a===i-1,active:this.isTabActive(a)}};return c(this.ptm("tab.".concat(n),{tab:r}),this.ptm("tabpanel.".concat(n),{tabpanel:r}),this.ptm("tabpanel.".concat(n),r),this.ptmo(this.getTabProp(e,"pt"),n,r))},onScroll:function(e){this.scrollable&&this.updateButtonState(),e.preventDefault()},onPrevButtonClick:function(){var e=this.$refs.content,n=d.getWidth(e),a=e.scrollLeft-n;e.scrollLeft=a<=0?0:a},onNextButtonClick:function(){var e=this.$refs.content,n=d.getWidth(e)-this.getVisibleButtonWidths(),a=e.scrollLeft+n,i=e.scrollWidth-n;e.scrollLeft=a>=i?i:a},onTabClick:function(e,n,a){this.changeActiveIndex(e,n,a),this.$emit("tab-click",{originalEvent:e,index:a})},onTabKeyDown:function(e,n,a){switch(e.code){case"ArrowLeft":this.onTabArrowLeftKey(e);break;case"ArrowRight":this.onTabArrowRightKey(e);break;case"Home":this.onTabHomeKey(e);break;case"End":this.onTabEndKey(e);break;case"PageDown":this.onPageDownKey(e);break;case"PageUp":this.onPageUpKey(e);break;case"Enter":case"Space":this.onTabEnterKey(e,n,a);break}},onTabArrowRightKey:function(e){var n=this.findNextHeaderAction(e.target.parentElement);n?this.changeFocusedTab(e,n):this.onTabHomeKey(e),e.preventDefault()},onTabArrowLeftKey:function(e){var n=this.findPrevHeaderAction(e.target.parentElement);n?this.changeFocusedTab(e,n):this.onTabEndKey(e),e.preventDefault()},onTabHomeKey:function(e){var n=this.findFirstHeaderAction();this.changeFocusedTab(e,n),e.preventDefault()},onTabEndKey:function(e){var n=this.findLastHeaderAction();this.changeFocusedTab(e,n),e.preventDefault()},onPageDownKey:function(e){this.scrollInView({index:this.$refs.nav.children.length-2}),e.preventDefault()},onPageUpKey:function(e){this.scrollInView({index:0}),e.preventDefault()},onTabEnterKey:function(e,n,a){this.changeActiveIndex(e,n,a),e.preventDefault()},findNextHeaderAction:function(e){var n=arguments.length>1&&arguments[1]!==void 0?arguments[1]:!1,a=n?e:e.nextElementSibling;return a?d.getAttribute(a,"data-p-disabled")||d.getAttribute(a,"data-pc-section")==="inkbar"?this.findNextHeaderAction(a):d.findSingle(a,'[data-pc-section="headeraction"]'):null},findPrevHeaderAction:function(e){var n=arguments.length>1&&arguments[1]!==void 0?arguments[1]:!1,a=n?e:e.previousElementSibling;return a?d.getAttribute(a,"data-p-disabled")||d.getAttribute(a,"data-pc-section")==="inkbar"?this.findPrevHeaderAction(a):d.findSingle(a,'[data-pc-section="headeraction"]'):null},findFirstHeaderAction:function(){return this.findNextHeaderAction(this.$refs.nav.firstElementChild,!0)},findLastHeaderAction:function(){return this.findPrevHeaderAction(this.$refs.nav.lastElementChild,!0)},changeActiveIndex:function(e,n,a){!this.getTabProp(n,"disabled")&&this.d_activeIndex!==a&&(this.d_activeIndex=a,this.$emit("update:activeIndex",a),this.$emit("tab-change",{originalEvent:e,index:a}),this.scrollInView({index:a}))},changeFocusedTab:function(e,n){if(n&&(d.focus(n),this.scrollInView({element:n}),this.selectOnFocus)){var a=parseInt(n.parentElement.dataset.index,10),i=this.tabs[a];this.changeActiveIndex(e,i,a)}},scrollInView:function(e){var n=e.element,a=e.index,i=a===void 0?-1:a,r=n||this.$refs.nav.children[i];r&&r.scrollIntoView&&r.scrollIntoView({block:"nearest"})},updateInkBar:function(){var e=this.$refs.nav.children[this.d_activeIndex];this.$refs.inkbar.style.width=d.getWidth(e)+"px",this.$refs.inkbar.style.left=d.getOffset(e).left-d.getOffset(this.$refs.nav).left+"px"},updateButtonState:function(){var e=this.$refs.content,n=e.scrollLeft,a=e.scrollWidth,i=d.getWidth(e);this.isPrevButtonDisabled=n===0,this.isNextButtonDisabled=parseInt(n)===a-i},getVisibleButtonWidths:function(){var e=this.$refs,n=e.prevBtn,a=e.nextBtn;return[n,a].reduce(function(i,r){return r?i+d.getWidth(r):i},0)}},computed:{tabs:function(){var e=this;return this.$slots.default().reduce(function(n,a){return e.isTabPanel(a)?n.push(a):a.children&&a.children instanceof Array&&a.children.forEach(function(i){e.isTabPanel(i)&&n.push(i)}),n},[])},prevButtonAriaLabel:function(){return this.$primevue.config.locale.aria?this.$primevue.config.locale.aria.previous:void 0},nextButtonAriaLabel:function(){return this.$primevue.config.locale.aria?this.$primevue.config.locale.aria.next:void 0}},directives:{ripple:L},components:{ChevronLeftIcon:j,ChevronRightIcon:N}};function g(t){"@babel/helpers - typeof";return g=typeof Symbol=="function"&&typeof Symbol.iterator=="symbol"?function(e){return typeof e}:function(e){return e&&typeof Symbol=="function"&&e.constructor===Symbol&&e!==Symbol.prototype?"symbol":typeof e},g(t)}function S(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var a=Object.getOwnPropertySymbols(t);e&&(a=a.filter(function(i){return Object.getOwnPropertyDescriptor(t,i).enumerable})),n.push.apply(n,a)}return n}function u(t){for(var e=1;e<arguments.length;e++){var n=arguments[e]!=null?arguments[e]:{};e%2?S(Object(n),!0).forEach(function(a){M(t,a,n[a])}):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):S(Object(n)).forEach(function(a){Object.defineProperty(t,a,Object.getOwnPropertyDescriptor(n,a))})}return t}function M(t,e,n){return e=Q(e),e in t?Object.defineProperty(t,e,{value:n,enumerable:!0,configurable:!0,writable:!0}):t[e]=n,t}function Q(t){var e=G(t,"string");return g(e)==="symbol"?e:String(e)}function G(t,e){if(g(t)!=="object"||t===null)return t;var n=t[Symbol.toPrimitive];if(n!==void 0){var a=n.call(t,e||"default");if(g(a)!=="object")return a;throw new TypeError("@@toPrimitive must return a primitive value.")}return(e==="string"?String:Number)(t)}var J=["tabindex","aria-label"],X=["data-p-highlight","data-p-disabled","data-pc-index","data-p-active"],Y=["id","tabindex","aria-disabled","aria-selected","aria-controls","onClick","onKeydown"],Z=["tabindex","aria-label"],_=["id","aria-labelledby","data-pc-index","data-p-active"];function ee(t,e,n,a,i,r){var f=V("ripple");return l(),p("div",c({class:t.cx("root")},t.ptm("root"),{"data-pc-name":"tabview"}),[b("div",c({class:t.cx("navContainer")},t.ptm("navContainer")),[t.scrollable&&!i.isPrevButtonDisabled?y((l(),p("button",c({key:0,ref:"prevBtn",type:"button",class:t.cx("previousButton"),tabindex:t.tabindex,"aria-label":r.prevButtonAriaLabel,onClick:e[0]||(e[0]=function(){return r.onPrevButtonClick&&r.onPrevButtonClick.apply(r,arguments)})},u(u({},t.previousButtonProps),t.ptm("previousButton")),{"data-pc-group-section":"navbutton"}),[A(t.$slots,"previcon",{},function(){return[(l(),v(m(t.prevIcon?"span":"ChevronLeftIcon"),c({"aria-hidden":"true",class:t.prevIcon},t.ptm("previousIcon")),null,16,["class"]))]})],16,J)),[[f]]):h("",!0),b("div",c({ref:"content",class:t.cx("navContent"),onScroll:e[1]||(e[1]=function(){return r.onScroll&&r.onScroll.apply(r,arguments)})},t.ptm("navContent")),[b("ul",c({ref:"nav",class:t.cx("nav"),role:"tablist"},t.ptm("nav")),[(l(!0),p(w,null,x(r.tabs,function(o,s){return l(),p("li",c({key:r.getKey(o,s),style:r.getTabProp(o,"headerStyle"),class:t.cx("tab.header",{tab:o,index:s}),role:"presentation"},u(u(u({},r.getTabProp(o,"headerProps")),r.getTabPT(o,"root",s)),r.getTabPT(o,"header",s)),{"data-pc-name":"tabpanel","data-p-highlight":i.d_activeIndex===s,"data-p-disabled":r.getTabProp(o,"disabled"),"data-pc-index":s,"data-p-active":i.d_activeIndex===s}),[y((l(),p("a",c({id:r.getTabHeaderActionId(s),class:t.cx("tab.headerAction"),tabindex:r.getTabProp(o,"disabled")||!r.isTabActive(s)?-1:t.tabindex,role:"tab","aria-disabled":r.getTabProp(o,"disabled"),"aria-selected":r.isTabActive(s),"aria-controls":r.getTabContentId(s),onClick:function(P){return r.onTabClick(P,o,s)},onKeydown:function(P){return r.onTabKeyDown(P,o,s)}},u(u({},r.getTabProp(o,"headerActionProps")),r.getTabPT(o,"headerAction",s))),[o.props&&o.props.header?(l(),p("span",c({key:0,class:t.cx("tab.headerTitle")},r.getTabPT(o,"headerTitle",s)),H(o.props.header),17)):h("",!0),o.children&&o.children.header?(l(),v(m(o.children.header),{key:1})):h("",!0)],16,Y)),[[f]])],16,X)}),128)),b("li",c({ref:"inkbar",class:t.cx("inkbar"),role:"presentation","aria-hidden":"true"},t.ptm("inkbar")),null,16)],16)],16),t.scrollable&&!i.isNextButtonDisabled?y((l(),p("button",c({key:1,ref:"nextBtn",type:"button",class:t.cx("nextButton"),tabindex:t.tabindex,"aria-label":r.nextButtonAriaLabel,onClick:e[2]||(e[2]=function(){return r.onNextButtonClick&&r.onNextButtonClick.apply(r,arguments)})},u(u({},t.nextButtonProps),t.ptm("nextButton")),{"data-pc-group-section":"navbutton"}),[A(t.$slots,"nexticon",{},function(){return[(l(),v(m(t.nextIcon?"span":"ChevronRightIcon"),c({"aria-hidden":"true",class:t.nextIcon},t.ptm("nextIcon")),null,16,["class"]))]})],16,Z)),[[f]]):h("",!0)],16),b("div",c({class:t.cx("panelContainer")},t.ptm("panelContainer")),[(l(!0),p(w,null,x(r.tabs,function(o,s){return l(),p(w,{key:r.getKey(o,s)},[!t.lazy||r.isTabActive(s)?y((l(),p("div",c({key:0,id:r.getTabContentId(s),style:r.getTabProp(o,"contentStyle"),class:t.cx("tab.content",{tab:o}),role:"tabpanel","aria-labelledby":r.getTabHeaderActionId(s)},u(u(u({},r.getTabProp(o,"contentProps")),r.getTabPT(o,"root",s)),r.getTabPT(o,"content",s)),{"data-pc-name":"tabpanel","data-pc-index":s,"data-p-active":i.d_activeIndex===s}),[(l(),v(m(o)))],16,_)),[[F,t.lazy?!0:r.isTabActive(s)]]):h("",!0)],64)}),128))],16)],16)}D.render=ee;var te={},ne={name:"BaseTabPanel",extends:K,props:{header:null,headerStyle:null,headerClass:null,headerProps:null,headerActionProps:null,contentStyle:null,contentClass:null,contentProps:null,disabled:Boolean},style:te},O={name:"TabPanel",extends:ne};function ae(t,e,n,a,i,r){return A(t.$slots,"default")}O.render=ae;const re={class:"tw-flex tw-flex-col sm:tw-w-32 tw-max-w-[8rem] tw-text-center tw-mx-0.5"},ie={class:"tw-text-sm tw-font-normal"},se=W({__name:"Tab",props:{tabs:{type:Object,default:{}},active:{type:String,default:""}},emits:["changeTab"],setup(t,{emit:e}){const n=t,a=e,{t:i}=R();function r(f){a("changeTab",Object.keys(n.tabs)[f.index])}return(f,o)=>(l(),v(I(D),{activeIndex:Object.keys(t.tabs).indexOf(t.active),onTabClick:r},{default:k(()=>[(l(!0),p(w,null,x(t.tabs,(s,T)=>(l(),v(I(O),null,{header:k(()=>[b("div",re,[b("i",{class:C([s.icon,"fa-2x tw-mb-3"])},null,2),b("div",ie,H(I(i)(s.label)),1),b("div",{class:C([{"tw-bg-pri-900":t.active===T},"tw-h-1 tw-w-full tw-rounded-full tw-mt-2"])},null,2)])]),_:2},1024))),256))]),_:1},8,["activeIndex"]))}});export{se as _};
//# sourceMappingURL=Tab.vue_vue_type_script_setup_true_lang-2808ef52.js.map
