const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
async function call(url,options){
  $('msg').textContent='Kaam chal raha hai...';
  try{const r=await fetch(url,options);const d=await r.json();
    if(!r.ok)throw new Error(JSON.stringify(d.detail));$('msg').textContent='';return d;}
  catch(e){$('msg').textContent='Error: '+e.message;throw e;}
}
const post=(url,body)=>call(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
const stats=list=>$('stats').innerHTML=list.map(([k,v])=>`<div class="card">${esc(k)}<b>${esc(v)}</b></div>`).join('');
const table=(id,rows,cols)=>$(id).innerHTML='<table><tr>'+cols.map(c=>`<th>${esc(c)}</th>`).join('')+'</tr>'
  +rows.map(r=>'<tr>'+cols.map(c=>`<td>${esc(r[c])}</td>`).join('')+'</tr>').join('')+'</table>';
function bars(id,items,suffix=''){
  const max=Math.max(1,...items.map(i=>i[1]));
  $(id).innerHTML=items.map(([k,v])=>`<div class="row"><span>${esc(k)}</span><div class="bar" style="width:${v/max*100}%"></div><span>${v}${suffix}</span></div>`).join('');
}
