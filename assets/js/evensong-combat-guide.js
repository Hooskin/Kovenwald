/* Independent progressive enhancements for the combat chapter. */
(() => {
  const filter=document.getElementById("ev-condition-filter"),cards=[...document.querySelectorAll(".ev-condition-card")];
  const count=document.getElementById("ev-condition-count");
  if(filter&&count&&cards.length){
    const norm=s=>s.toLocaleLowerCase("fr").normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[’']/g,"'");
    filter.closest(".ev-condition-filter").hidden=false;
    const update=()=>{let n=0;for(const card of cards){card.hidden=!norm(card.textContent).includes(norm(filter.value.trim()));if(!card.hidden)n++;}count.textContent=n+" / "+cards.length+" conditions";};
    filter.addEventListener("input",update);update();
  }
  const diagram=document.getElementById("ev-shot-diagram");
  if(diagram){
    const buttons=[...diagram.querySelectorAll("[data-shot]")],line=diagram.querySelector("#ev-shot-line"),ally=diagram.querySelector("#ev-shot-ally"),label=diagram.querySelector("#ev-shot-allylabel"),target=diagram.querySelector("#ev-shot-target"),caption=diagram.querySelector("#ev-shot-caption");
    if(buttons.length===2&&line&&ally&&label&&target&&caption){
      diagram.querySelector(".ev-combat-tabs").hidden=false;
      function shot(dodge){for(const b of buttons)b.setAttribute("aria-pressed",String((b.dataset.shot==="dodge")===dodge));line.setAttribute("d",dodge?"M83 107.35H515":"M83 107.35H299");ally.setAttribute("transform",dodge?"translate(299 62)":"translate(299 107.35)");label.setAttribute("y",dodge?"30":"147");target.setAttribute("cx",dodge?"515":"299");caption.textContent=dodge?"L’allié esquive : le projectile poursuit sa trajectoire.":"Le projectile s’arrête au premier combattant touché.";}
      for(const b of buttons)b.addEventListener("click",()=>shot(b.dataset.shot==="dodge"));
    }
  }
  const calc=document.getElementById("ev-combat-calculator"),max=document.getElementById("ev-max-damage"),slots=document.getElementById("ev-number-slots"),success=document.getElementById("ev-success-slots"),out=document.getElementById("ev-damage-result");
  if(calc&&max&&slots&&success&&out){
    const compute=()=>{const value=Math.round(Math.max(0,Number(max.value)||0)*Number(success.value)/Number(slots.value));out.value=value+" dégât"+(value===1?"":"s");};
    const fill=()=>{const old=Number(success.value),n=Number(slots.value);success.replaceChildren(...Array.from({length:n+1},(_,i)=>new Option(String(i),String(i))));success.value=String(Math.min(old,n));compute();};
    slots.addEventListener("change",fill);success.addEventListener("change",compute);max.addEventListener("input",compute);fill();calc.hidden=false;
  }
})();
