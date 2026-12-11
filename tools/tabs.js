(function(){var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));if(!tabs.length)return;
document.documentElement.classList.add('js');
function show(k,scroll){var found=false;tabs.forEach(function(t){var on=t.dataset.tab===k;if(on)found=true;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;});
if(!found)return false;document.querySelectorAll('[data-panel]').forEach(function(p){p.hidden=p.dataset.panel!==k;});
if(scroll){var bar=document.querySelector('.tabs');window.scrollTo({top:bar.offsetTop-4,behavior:'smooth'});}return true;}
function fromHash(scroll){var h=location.hash.slice(1);if(!h){show(tabs[0].dataset.tab);return;}var k=h.split('-')[0];
if(show(k,false)){var el=document.getElementById(h);if(el&&el!==document.getElementById('p-'+k))setTimeout(function(){el.scrollIntoView();},0);else if(scroll)show(k,true);}else show(tabs[0].dataset.tab);}
tabs.forEach(function(t,i){t.addEventListener('click',function(){history.replaceState(null,'','#'+t.dataset.tab);show(t.dataset.tab,true);});
t.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;var n=tabs[(i+d+tabs.length)%tabs.length];n.focus();n.click();});});
document.querySelectorAll('[data-goto]').forEach(function(b){b.addEventListener('click',function(){history.replaceState(null,'','#'+b.dataset.goto);show(b.dataset.goto,true);});});
window.addEventListener('hashchange',function(){fromHash(true);});fromHash(false);})();
