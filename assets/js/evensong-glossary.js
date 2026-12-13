(() => {
  "use strict";
  const main=document.getElementById("main-content"), data=document.getElementById("ev-glossary-data");
  if(!main||!data)return;
  const normalize=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLocaleLowerCase("fr").replace(/[’']/g,"'").trim();
  const canonical=s=>s.replace(/[’']/g,"'");
  const records=[...data.querySelectorAll("[data-term]")].map(el=>({
    id:el.dataset.term,glyph:el.dataset.glyph,exact:el.dataset.exact==="true",aliases:JSON.parse(el.dataset.aliases),scopes:JSON.parse(el.dataset.definitionScopes||"[]"),
    name:el.querySelector(".ev-glossary-name").textContent,definition:el.querySelector(".ev-glossary-definition").textContent,
    href:el.querySelector(".ev-glossary-rule").getAttribute("href"),el
  }));
  const byId=new Map(records.map(r=>[r.id,r]));
  const aliases=new Map();
  for(const r of records)for(const a of r.aliases){
    const key=canonical(a).toLocaleLowerCase("fr");
    const existing=aliases.get(key)||[];existing.push({r,a:canonical(a)});aliases.set(key,existing);
  }
  const reEscape=s=>s.replace(/[.*+?^$|[\]\\]/g,"\\$&").replace(/'/g,"['’]");
  const pattern=new RegExp("(?<![\\p{L}\\p{N}])(?:"+[...aliases.keys()].sort((a,b)=>b.length-a.length).map(reEscape).join("|")+")(?![\\p{L}\\p{N}])","giu");
  function resolve(value){
    const key=canonical(value),matches=aliases.get(key.toLocaleLowerCase("fr"))||[];
    return matches.find(x=>!x.r.exact||x.a===key)?.r;
  }
  // Track the actual heading hierarchy, not just the destination anchor:
  // a term is not a reference when the current passage already defines it.
  const scopesByBlock=new WeakMap(), headingStack=[];
  for(const block of main.children){
    const heading=/^H([1-6])$/.exec(block.tagName);
    if(heading){
      const level=Number(heading[1]);
      while(headingStack.length&&headingStack[headingStack.length-1].level>=level)headingStack.pop();
      headingStack.push({level,id:block.id});
    }
    scopesByBlock.set(block,new Set(headingStack.map(h=>h.id).filter(Boolean)));
  }
  function isDefinition(r,element){
    if(element.closest(".ev-result-figure figcaption,.ev-condition-card-title"))return true;
    let block=element;
    while(block.parentElement&&block.parentElement!==main)block=block.parentElement;
    const scopes=scopesByBlock.get(block);
    return !!scopes&&r.scopes.some(id=>scopes.has(id));
  }
  // Existing icons and controls retain their original semantics. Common ambiguous
  // words are only decorated in their game-specific contexts.
  function allowed(r,value,node){
    if(isDefinition(r,node.parentElement))return false;
    if(r.id==="condition"&&!node.parentElement.closest(".ev-condition-card")&&!/\bcondition (?:associée|déjà|permanente|négative|positive)/iu.test(node.nodeValue))return false;
    return true;
  }
  const icon=g=>{const i=document.createElement("i");i.className="ra ra-"+g;i.setAttribute("aria-hidden","true");return i;};
  function decorate(a,r){
    a.classList.add("ev-glossary-term");a.dataset.glossaryTerm=r.id;
    a.setAttribute("aria-haspopup","dialog");a.setAttribute("aria-expanded","false");a.setAttribute("aria-controls","ev-glossary-popup");
    return a;
  }
  function term(text,r){
    const a=document.createElement("a");a.href=r.href;a.textContent=text;return decorate(a,r);
  }
  const excluded="a,button,input,select,textarea,label,code,pre,script,style,svg,.ev-glossary-index,#ev-glossary-data,.ev-glossary-search,.ev-creation-warning,.ev-editorial-formula,.ev-slot-sequence,.ev-chapter-index,.ev-combat-tabs,.ev-book-footer";
  const selector="p,li,figcaption,.ev-condition-card-title strong,.ev-weapon-stat,.ev-weapon-attack .ev-editorial-kicker,.ev-weapon-damage span,.ev-editorial-card-title strong,.ev-mechanical-row strong,.ev-mechanical-row small,.ev-creation-resources span";
  // Explicit links remain valid rule links if JavaScript is unavailable.
  for(const a of main.querySelectorAll("a[href]")){
    if(a.closest("#ev-glossary-data,.ev-chapter-index,.ev-book-footer"))continue;
    const r=byId.get(a.dataset.glossaryTerm)||resolve(a.textContent.trim());
    if(r&&a.hash&&(!a.hostname||a.hostname===location.hostname)){
      if(isDefinition(r,a))a.replaceWith(...a.childNodes);
      else decorate(a,r);
    }
  }
  for(const block of main.querySelectorAll(selector)){
    if(block.closest(excluded))continue;
    // Process nested blocks only once, without touching card structure.
    const seen=new Set();
    const walker=document.createTreeWalker(block,NodeFilter.SHOW_TEXT,{acceptNode(n){
      const p=n.parentElement;if(!p||p.closest(excluded)||p.closest(selector)!==block)return NodeFilter.FILTER_REJECT;
      return n.nodeValue.trim()?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT;
    }});
    const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
    for(const n of nodes){
      const text=n.nodeValue;let cursor=0,changed=false;const fragment=document.createDocumentFragment();
      pattern.lastIndex=0;
      for(const m of text.matchAll(pattern)){
        const r=resolve(m[0]);if(!r||seen.has(r.id)||!allowed(r,m[0],n))continue;
        fragment.append(text.slice(cursor,m.index));
        fragment.append(term(m[0],r));cursor=m.index+m[0].length;seen.add(r.id);changed=true;
      }
      if(changed){fragment.append(text.slice(cursor));n.replaceWith(fragment);}
    }
  }
  const popup=document.createElement("aside");popup.id="ev-glossary-popup";popup.className="ev-glossary-popup";popup.hidden=true;popup.setAttribute("role","dialog");popup.setAttribute("aria-labelledby","ev-glossary-popup-title");
  const head=document.createElement("div");head.className="ev-glossary-popup-head";
  const title=document.createElement("strong");title.id="ev-glossary-popup-title";title.className="ev-glossary-popup-title";
  const close=document.createElement("button");close.type="button";close.className="ev-glossary-popup-close";close.textContent="×";close.setAttribute("aria-label","Fermer la définition");
  const desc=document.createElement("p");const rule=document.createElement("a");rule.textContent="Consulter la règle complète";
  head.append(title,close);popup.append(head,desc,rule);document.body.append(popup);
  let current=null,pinned=false,timer=0,skipFocus=false;
  function cancel(){clearTimeout(timer);}
  function position(){
    if(!current||popup.hidden)return;
    const rect=current.getBoundingClientRect(),gap=8,pad=12;
    if(rect.bottom<0||rect.top>innerHeight){hide(false);return;}
    const w=popup.offsetWidth,h=popup.offsetHeight;
    let x=Math.max(pad,Math.min(rect.left,innerWidth-w-pad));
    let y=rect.bottom+gap;
    if(y+h>innerHeight-pad&&rect.top-h-gap>=pad)y=rect.top-h-gap;
    y=Math.max(pad,Math.min(y,innerHeight-h-pad));
    popup.style.left=x+"px";popup.style.top=y+"px";
  }
  function hide(restore=false){
    cancel();const previous=current;
    if(previous)previous.setAttribute("aria-expanded","false");
    popup.hidden=true;current=null;pinned=false;
    if(restore&&previous){skipFocus=true;previous.focus({preventScroll:true});skipFocus=false;}
  }
  function show(a,pin=false,focus=false){
    const r=byId.get(a.dataset.glossaryTerm);if(!r)return;
    cancel();if(current&&current!==a)current.setAttribute("aria-expanded","false");
    if(current!==a)pinned=false;
    current=a;pinned=pinned||pin;a.setAttribute("aria-expanded","true");
    head.querySelector(".ra")?.remove();head.prepend(icon(r.glyph));
    title.textContent=r.name;desc.textContent=r.definition;rule.href=r.href;popup.hidden=false;position();
    if(focus)close.focus({preventScroll:true});
  }
  function later(){cancel();if(!pinned)timer=setTimeout(()=>{if(!pinned)hide(false);},170);}
  const getTerm=el=>el instanceof Element?el.closest(".ev-glossary-term"):null;
  document.addEventListener("pointerover",ev=>{const a=getTerm(ev.target);if(a&&ev.pointerType==="mouse"&&!pinned&&a!==current)show(a);});
  document.addEventListener("pointerout",ev=>{const a=getTerm(ev.target);if(a&&a===current&&!a.contains(ev.relatedTarget)&&!popup.contains(ev.relatedTarget))later();});
  popup.addEventListener("pointerenter",cancel);popup.addEventListener("pointerleave",ev=>{if(!current?.contains(ev.relatedTarget))later();});
  document.addEventListener("focusin",ev=>{if(skipFocus)return;const a=getTerm(ev.target);if(a&&!pinned&&a.matches(":focus-visible"))show(a);else if(!popup.contains(ev.target)&&!a&&!pinned)hide(false);});
  document.addEventListener("click",ev=>{
    const a=getTerm(ev.target);
    if(a){if(ev.ctrlKey||ev.metaKey||ev.shiftKey||ev.altKey)return;ev.preventDefault();if(a===current&&pinned)hide(true);else show(a,true,ev.detail===0);return;}
    if(!popup.contains(ev.target))hide(false);
  });
  document.addEventListener("keydown",ev=>{if(ev.key==="Escape"&&current){ev.preventDefault();hide(true);}else if(ev.key===" "&&getTerm(ev.target)){ev.preventDefault();show(getTerm(ev.target),true,true);}});
  close.addEventListener("click",()=>hide(true));rule.addEventListener("click",()=>hide(false));
  addEventListener("resize",position);addEventListener("scroll",position,{passive:true});
  const search=document.getElementById("ev-glossary-query"),status=document.getElementById("ev-glossary-status");
  if(search&&status){
    search.closest(".ev-glossary-search").hidden=false;
    const filter=()=>{const q=normalize(search.value);let n=0;for(const r of records){r.el.hidden=!normalize([r.name,r.definition,...r.aliases].join(" ")).includes(q);if(!r.el.hidden)n++;}status.textContent=n+" / "+records.length+" termes";};
    search.addEventListener("input",filter);filter();
    addEventListener("hashchange",()=>{const r=records.find(r=>"#"+r.el.id===location.hash);if(r&&r.el.hidden){search.value="";filter();}});
  }
})();