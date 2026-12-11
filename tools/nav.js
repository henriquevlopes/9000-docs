(function(){var links=[].slice.call(document.querySelectorAll('.toc a[href^="#"]'));if(!links.length||!('IntersectionObserver' in window))return;
var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});
var obs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.remove('on');});var a=map[e.target.id];if(a)a.classList.add('on');}});},{rootMargin:'-80px 0px -70% 0px'});
document.querySelectorAll('section[id]').forEach(function(s){obs.observe(s);});})();
(function(){var q=document.getElementById('q'),r=document.getElementById('qr');if(!q||!window.IDX)return;
function esc(t){return t.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function run(){var v=q.value.trim().toLowerCase();if(v.length<2){r.hidden=true;return;}var words=v.split(/\s+/);
var hits=IDX.map(function(e){var t=(e[1]+' '+e[3]).toLowerCase(),sc=0;for(var i=0;i<words.length;i++){if(t.indexOf(words[i])<0)return null;sc+=(e[1].toLowerCase().indexOf(words[i])>=0?5:1);}return[sc,e];}).filter(Boolean).sort(function(a,b){return b[0]-a[0];}).slice(0,8);
if(!hits.length){r.innerHTML='<p class="none">Nothing found. Try another word.</p>';r.hidden=false;return;}
r.innerHTML=hits.map(function(h){var e=h[1],txt=e[3],i=txt.toLowerCase().indexOf(words[0]),snip=txt.slice(Math.max(0,i-40),i+90);return '<a href="'+(window.BASE||'')+e[2]+'"><small>'+esc(e[0])+'</small><b>'+esc(e[1])+'</b><span>…'+esc(snip)+'…</span></a>';}).join('');r.hidden=false;}
q.addEventListener('input',run);q.addEventListener('focus',run);
q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';r.hidden=true;q.blur();}if(e.key==='Enter'){var a=r.querySelector('a');if(a)location.href=a.href;}});
document.addEventListener('click',function(e){if(!e.target.closest('.search'))r.hidden=true;});
document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();}});})();

(function(){var b=document.querySelector('.theme');if(!b)return;b.addEventListener('click',function(){var r=document.documentElement,cur=r.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'),n=cur==='dark'?'light':'dark';r.setAttribute('data-theme',n);try{localStorage.setItem('t9-theme',n)}catch(e){}});})();
