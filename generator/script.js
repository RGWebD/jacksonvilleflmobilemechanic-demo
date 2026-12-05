(()=>{const d=document,rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
// intro once per session
const intro=d.getElementById('intro');
if(intro&&!rm){let seen=false;try{seen=sessionStorage.getItem('jbmm-intro')}catch(e){}
 if(!seen){intro.hidden=false;const done=()=>{intro.classList.add('out');setTimeout(()=>intro.remove(),700);try{sessionStorage.setItem('jbmm-intro','1')}catch(e){}};
 intro.addEventListener('click',done);d.addEventListener('keydown',e=>{if(e.key==='Escape')done()},{once:true});setTimeout(done,2700)}else intro.remove()}else if(intro)intro.remove();
// menu
const m=d.querySelector('.menu'),nav=d.getElementById('nav');
if(m){m.addEventListener('click',()=>{const o=m.getAttribute('aria-expanded')!=='true';m.setAttribute('aria-expanded',o);nav.classList.toggle('open',o);d.body.classList.toggle('navopen',o)});
 d.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){m.click();m.focus()}})}
// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');
 e.target.querySelectorAll&&e.target.querySelectorAll('.od-col').forEach(c=>{c.firstChild.style.transform=`translateY(-${(+c.dataset.d)*10}%)`});io.unobserve(e.target)}}),{threshold:.18,rootMargin:'0px 0px -5% 0px'});
d.querySelectorAll('.reveal,.flourish,.door').forEach(el=>io.observe(el));
if(rm)d.querySelectorAll('.od-col').forEach(c=>{c.firstChild.style.transform=`translateY(-${(+c.dataset.d)*10}%)`});
// symptom picker
const chips=d.querySelectorAll('.chip'),ans=d.querySelector('.answers');
chips.forEach(c=>c.addEventListener('click',()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));
 ans.classList.add('picked');ans.querySelectorAll('.ans').forEach(a=>a.hidden=a.dataset.svc!==c.dataset.svc)}));
// call notes
const f=d.getElementById('prep');
if(f){const out=d.getElementById('prepOut');const txt=()=>{const v=n=>f.elements[n].value.trim();
 return [v('veh')&&'Vehicle: '+v('veh'),v('loc')&&'Location: '+v('loc'),v('svc')&&'Service: '+v('svc'),v('what')&&'Problem: '+v('what')].filter(Boolean).join('\n')};
 f.addEventListener('input',()=>{out.textContent=txt()});
 d.getElementById('prepCopy').addEventListener('click',async()=>{const t=txt();if(!t){out.textContent='Add a detail or two first.';return}
  try{await navigator.clipboard.writeText(t);out.textContent=t+'\n\nCopied. Have it in front of you when you call.'}catch(e){out.textContent=t}})}
})();
