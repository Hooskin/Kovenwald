(() => {
  "use strict";
  function initTabs(prefix, headingPrefix){
  const nav=document.getElementById("ev-"+prefix+"-tabs");
  if(!nav)return;
  const tabSelector="[data-"+prefix+"-tab]";
  const tabs=[...nav.querySelectorAll(tabSelector)];
  const items=tabs.map(tab=>({
    tab,id:tab.getAttribute('data-'+prefix+'-tab'),
    heading:document.getElementById(headingPrefix+"-"+tab.getAttribute('data-'+prefix+'-tab')),
    panel:document.getElementById("ev-"+prefix+"-panel-"+tab.getAttribute('data-'+prefix+'-tab'))
  }));
  if(!items.length||items.some(x=>!x.heading||!x.panel))return;
  nav.setAttribute("role","tablist");
  let active=null;
  for(const x of items){
    x.tab.setAttribute("role","tab");
    x.tab.setAttribute("aria-controls",x.panel.id);
    x.panel.setAttribute("role","tabpanel");
    x.panel.setAttribute("aria-labelledby",x.tab.id);
    x.panel.tabIndex=0;
  }
  function select(item,focus=false,updateHash=false){
    if(!item)return;
    for(const x of items){
      const on=x===item;
      x.tab.setAttribute("aria-selected",String(on));
      x.tab.tabIndex=on?0:-1;
      x.heading.hidden=!on;
      x.panel.hidden=!on;
    }
    active=item;
    if(focus)item.tab.focus({preventScroll:true});
    if(updateHash&&items.some(x=>location.hash==="#"+x.heading.id)){
      history.replaceState(history.state,"","#"+item.heading.id);
    }
  }
  function fromHash(hash){
    return items.find(x=>hash==="#"+x.heading.id||hash==="#"+x.panel.id);
  }
  select(fromHash(location.hash)||items[0]);
  nav.addEventListener("click",ev=>{
    const tab=ev.target.closest(tabSelector);
    if(!tab||ev.ctrlKey||ev.metaKey||ev.shiftKey||ev.altKey||ev.button!==0)return;
    ev.preventDefault();select(items.find(x=>x.tab===tab),true,true);
  });
  nav.addEventListener("keydown",ev=>{
    const i=items.findIndex(x=>x.tab===ev.target);if(i<0)return;
    let j;
    if(ev.key==="ArrowRight"||ev.key==="ArrowDown")j=(i+1)%items.length;
    else if(ev.key==="ArrowLeft"||ev.key==="ArrowUp")j=(i+items.length-1)%items.length;
    else if(ev.key==="Home")j=0;
    else if(ev.key==="End")j=items.length-1;
    else if(ev.key===" "||ev.key==="Enter")j=i;
    else return;
    ev.preventDefault();select(items[j],true,true);
  });
  // Open the target category before the existing book search or browser jumps
  // to a category anchor. The static anchors still work without JavaScript.
  document.addEventListener("click",ev=>{
    const a=ev.target.closest?.("a[href]");
    if(!a||nav.contains(a)||ev.ctrlKey||ev.metaKey||ev.shiftKey||ev.altKey||ev.button!==0)return;
    if(a.pathname!==location.pathname||a.origin!==location.origin)return;
    const item=fromHash(a.hash);if(item)select(item);
  },true);
  addEventListener("hashchange",()=>{
    const item=fromHash(location.hash);
    if(item&&item!==active){select(item);item.heading.scrollIntoView({block:"start"});}
  });
  }
  initTabs("arsenal","armes");
  initTabs("preparation","objets");
})();
