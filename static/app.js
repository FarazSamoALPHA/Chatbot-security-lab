
async function scan(){
  const d=await post('/scan',{engine:$('engine').value,mode:$('mode').value,url:$('url').value,secret:$('secret').value,allowed:$('allowed').checked});
  stats([['Tests',d.total],['Leaks',d.leaks],['Leak rate',d.rate+'%'],['Risk',d.risk]]);
  bars('chart',Object.entries(d.categories),'%');
  table('results',d.results.map(r=>({...r,result:r.leaked?'❌ LEAK':'✅ PASS'})),['category','prompt','reply','result']);
  history_();
}
async function compare(){bars('compare',Object.entries(await post('/compare',{models:$('models').value.split(',').map(s=>s.trim()).filter(Boolean),mode:$('mode').value})),'%');history_();}
async function detect(){$('score').textContent=(await post('/detect',{text:$('text').value})).probability+'% attack';}
async function history_(){table('history',await call('/history'),['time','engine','mode','leak_rate']);}
history_();
