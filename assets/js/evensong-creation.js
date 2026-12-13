(function () {
  'use strict';
  const START = 40, MIN = 30, MAX = 80, TOTAL = 380;
  const initial = () => Array(6).fill(START);
  const sum = values => values.reduce((a,b) => a+b, 0);
  const remaining = values => TOTAL-sum(values);
  const hp = values => 25+Math.floor(values[1]/10);
  function setValue(values,index,requested) {
    if (!Number.isInteger(index)||index<0||index>=6||!Number.isFinite(requested)) return values.slice();
    const next=values.slice();
    next[index]=Math.max(MIN,Math.min(MAX,values[index]+remaining(values),Math.trunc(requested)));
    return next;
  }
  if(typeof module==='object'&&module.exports){module.exports={initial,sum,remaining,hp,setValue};return;}
  const calculator=document.getElementById('creation-calculator');
  if(!calculator)return;
  const rows=Array.from(calculator.querySelectorAll('[data-attribute]'));
  let values=initial();
  const budget=document.getElementById('creation-remaining');
  const total=document.getElementById('creation-total');
  const status=document.getElementById('creation-status');
  const meter=document.getElementById('creation-meter-fill');
  const pv=document.getElementById('creation-hp');
  function render(){
    const left=remaining(values);
    budget.textContent=left;
    total.textContent=sum(values)+' / 380';
    status.textContent=left===0?'Répartition complète.':left+' '+(left===1?'point disponible.':'points disponibles.');
    meter.style.width=Math.max(0,Math.min(100,(140-left)/140*100))+'%';
    pv.textContent=hp(values);
    rows.forEach((row,i)=>{
      const range=row.querySelector('input[type=range]');
      const number=row.querySelector('input[type=number]');
      const upper=Math.min(MAX,values[i]+left);
      range.value=values[i];
      number.value=values[i];
      number.max=upper;
      range.setAttribute('aria-valuetext',values[i]+' pour cent');
      row.querySelector('[data-step="-1"]').disabled=values[i]<=MIN;
      row.querySelector('[data-step="1"]').disabled=values[i]>=upper;
      row.querySelector('.ev-creation-refund').textContent=values[i]<START?'+'+(START-values[i])+' points récupérés':'';
    });
  }
  function change(index,requested){values=setValue(values,index,requested);render();}
  rows.forEach((row,i)=>{
    const range=row.querySelector('input[type=range]');
    const number=row.querySelector('input[type=number]');
    range.addEventListener('input',()=>change(i,range.valueAsNumber));
    number.addEventListener('change',()=>change(i,number.valueAsNumber));
    number.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();change(i,number.valueAsNumber);}});
    row.querySelectorAll('[data-step]').forEach(button=>button.addEventListener('click',()=>change(i,values[i]+Number(button.dataset.step))));
  });
  document.getElementById('creation-reset').addEventListener('click',()=>{values=initial();render();});
  render();
  calculator.hidden=false;
})();
