{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const WA='94772658383';
const T=k=>(window.I18N&&window.I18N[k])||k,ROOT=window.ROOT||'';

/* header: shadow on scroll + mobile menu */
const top=$('.top');
const onScroll=()=>top&&top.classList.toggle('scrolled',scrollY>8);
addEventListener('scroll',onScroll,{passive:true});onScroll();
const mb=$('.menu-btn'),nav=$('.nav');
if(mb)mb.addEventListener('click',()=>{const o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.innerHTML=o?'✕':'☰'});
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav&&nav.classList.contains('open'))mb.click()});

/* light / dark toggle — instant switch, remembered */
const tb=$('.theme-btn'),R=document.documentElement;
const label=()=>tb&&tb.setAttribute('aria-label',R.dataset.theme==='dark'?tb.dataset.l:tb.dataset.d);label();
if(tb)tb.addEventListener('click',()=>{R.classList.add('no-tr');R.dataset.theme=R.dataset.theme==='dark'?'light':'dark';
  try{localStorage.setItem('ec-theme',R.dataset.theme)}catch(e){}label();requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.remove('no-tr')))});

/* reveal on scroll (directional) */
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
$$('.rv').forEach(el=>io.observe(el));

/* journey: goal-gradient fill */
$$('.journey').forEach(j=>{
  const items=$$('li',j);
  const jo=new IntersectionObserver(([e])=>{if(!e.isIntersecting)return;jo.disconnect();
    items.forEach((li,i)=>setTimeout(()=>{li.classList.add('on');j.style.setProperty('--p',items.length>1?i/(items.length-1):1)},250+i*320))},{threshold:.4});
  jo.observe(j);
});

/* images: skeleton until loaded */
const fade=img=>{const done=()=>{img.classList.add('ld');img.parentElement&&img.parentElement.classList.add('loaded')};if(img.complete&&img.naturalWidth)done();else img.addEventListener('load',done,{once:true})};
$$('img.fadein').forEach(fade);

/* gallery data */
const PH=[
 ['p02','Students lined up to welcome partner visitors at EPIC Campus','students'],
 ['p14','Partner visit to a classroom','students'],
 ['p17','Guest address in the Japanese classroom','students'],
 ['p15','Partners and team at the main hall','visits'],
 ['p05','Welcoming our visitors with flowers','visits'],
 ['p09','Partner delegation on campus','visits'],
 ['p11','Campus tour with the EPIC team','visits'],
 ['p01','Walking the campus grounds','visits'],
 ['p13','Students welcome the delegation','students'],
 ['p12','Guests with the student welcome line','visits'],
 ['p06','Partnership meeting at the Epic Ceylon office','office'],
 ['p08','Discussing placements with partners','office'],
 ['p04','EPIC team member talks with guests','visits'],
 ['p16','Refreshments in the campus lounge','visits'],
 ['p07','Student interview in progress','office'],
 ['p03','Student profile form, ready for processing','office'],
 ['p10','Passport handover, signed and recorded','office']];
const src=id=>`${ROOT}images/photos/${id}.jpg`,esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const strip=$('#strip');
if(strip)strip.innerHTML=['p14','p05','p02','p06','p11','p10'].map(id=>{const p=PH.find(x=>x[0]===id);return `<a href="gallery.html" class="skel"><img class="fadein" src="${src(id)}" alt="${esc(T(p[1]))}" loading="lazy"></a>`}).join('');
$$('#strip img').forEach(fade);

/* gallery page: filters + masonry + lightbox */
const mas=$('#masonry');
let list=PH.slice(),cur=0;
if(mas){
  mas.innerHTML=PH.map((p,i)=>`<button class="tile skel" data-cat="${p[2]}" data-i="${i}"><img class="fadein" src="${src(p[0])}" alt="${esc(T(p[1]))}" loading="lazy" width="1280" height="853"><figcaption>${esc(T(p[1]))}</figcaption></button>`).join('');
  $$('img',mas).forEach(fade);
  const cats=[['all',T('All')],['visits',T('Partner visits')],['students',T('Students & classes')],['office',T('Office & documents')]];
  $('#chips').innerHTML=cats.map(([k,l])=>`<button class="chip" data-k="${k}" aria-pressed="${k==='all'}">${l}<span class="num">${k==='all'?PH.length:PH.filter(p=>p[2]===k).length}</span></button>`).join('');
  $('#chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const k=b.dataset.k;
    $$('.chip').forEach(c=>c.setAttribute('aria-pressed',c===b));
    $$('.tile',mas).forEach(t=>{const show=k==='all'||t.dataset.cat===k;t.style.opacity=0;setTimeout(()=>{t.classList.toggle('hide',!show);requestAnimationFrame(()=>t.style.opacity=1)},180)});
    list=k==='all'?PH.slice():PH.filter(p=>p[2]===k)});
  mas.addEventListener('click',e=>{const t=e.target.closest('.tile');if(!t)return;const p=PH[+t.dataset.i];cur=list.indexOf(p);openLB(0,t)});
}
const lb=$('#lb');let lastFocus=null;
function show(dir){const p=list[cur],img=$('img',lb);img.className='';void img.offsetWidth;img.src=src(p[0]);img.alt=T(p[1]);$('p',lb).textContent=`${T(p[1])} · ${T('{i} of {n}').replace('{i}',cur+1).replace('{n}',list.length)}`;if(dir)img.className=dir>0?'in-r':'in-l'}
function openLB(d,from){lastFocus=from;show(d);lb.classList.add('open');document.body.style.overflow='hidden';$('.x',lb).focus()}
function closeLB(){lb.classList.remove('open');document.body.style.overflow='';lastFocus&&lastFocus.focus()}
function step(d){cur=(cur+d+list.length)%list.length;show(d)}
if(lb){
  $('.x',lb).onclick=closeLB;$('.pv',lb).onclick=()=>step(-1);$('.nx',lb).onclick=()=>step(1);
  lb.addEventListener('click',e=>{if(e.target===lb)closeLB()});
  addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')closeLB();if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
  lb.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)step(dx<0?1:-1);sx=null});
}

/* map: real Google map on the live site; drawn map where embeds are blocked */
$$('.map .frame').forEach(f=>{
  const blocked=/claude|anthropic|usercontent/.test(location.hostname)||location.protocol==='file:';
  if(!blocked){f.innerHTML='<iframe title="Map to Epic Ceylon, Galle" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Epic+Campus,+Sri+Dewamitha+Road,+Galle,+Sri+Lanka&z=16&output=embed"></iframe>'}
});

/* contact form: forgiving phone input, shake on error, designed success */
const f=$('#form');
if(f){
  const field=id=>$('#'+id).closest('.field');
  f.addEventListener('input',e=>{const fl=e.target.closest('.field');fl&&fl.classList.remove('bad')});
  f.addEventListener('submit',e=>{
    e.preventDefault();
    const name=$('#name').value.trim(),phone=$('#phone').value.trim(),digits=phone.replace(/\D/g,'');
    let ok=true;
    if(name.length<2){field('name').classList.add('bad');ok=false}
    if(digits.length<9){field('phone').classList.add('bad');ok=false}
    if(!ok){f.classList.remove('shake');void f.offsetWidth;f.classList.add('shake');(f.querySelector('.bad input')||{}).focus?.();return}
    const want=($('input[name=want]:checked')||{}).value||'';
    const msg=T("Hi Epic Ceylon! I'm {name} ({phone}). I'm interested in: {want}.").replace('{name}',name).replace('{phone}',phone).replace('{want}',want)+($('#msg').value.trim()?' '+$('#msg').value.trim():'');
    $('#wa-go').href=`https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
    $('#done-name').textContent=name.split(' ')[0];
    $('.done',f).classList.add('on');$('#wa-go').focus();
  });
  $('#again')&&$('#again').addEventListener('click',()=>{$('.done',f).classList.remove('on');f.reset();$('#name').focus()});
}
}
