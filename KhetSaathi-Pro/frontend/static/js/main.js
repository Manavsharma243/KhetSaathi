async function api(path, method='GET', body=null){
  const opts = { method, headers: {'Content-Type':'application/json'} };
  if(body) opts.body = JSON.stringify(body);
  const res = await fetch(path, opts);
  return await res.json();
}

function speak(text, lang='hi-IN'){
  if(!('speechSynthesis' in window)) return;
  const u = new SpeechSynthesisUtterance(text);
  u.lang = lang; u.rate = 0.95; speechSynthesis.speak(u);
}

async function voiceQuery(q){
  const r = await api('/api/voice', 'POST', {query: q});
  if(r.success){ speak(r.response); alert(r.response); }
}
