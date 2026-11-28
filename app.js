(() => {
  'use strict';
  document.documentElement.classList.add('js');
  const cfg = window.SITE_CONFIG || {}, token = cfg.token || {}, links = cfg.links || {};
  const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
  const validURL = v => {try {const u=new URL(v); return u.protocol==='https:' ? u.href : null;} catch{return null;}};
  $$('[data-token]').forEach(el => {const v=token[el.dataset.token]; el.textContent=v===null||v===undefined||v===''?'TBD':String(v);});
  if(typeof cfg.quote==='string' && cfg.quote.trim()){
    $$('[data-quote]').forEach(el => el.textContent=cfg.quote.trim());
    const quoteText=$('.quote-text'); if(quoteText) quoteText.textContent='“'+cfg.quote.trim()+'”';
  }
  if(cfg.notice) $('#notice').textContent=cfg.notice;
  $$('[data-link]').forEach(el=>{const url=validURL(links[el.dataset.link]); if(url){el.href=url;el.target='_blank';el.rel='noopener noreferrer';el.removeAttribute('aria-disabled');el.removeAttribute('title');}else{el.removeAttribute('href');el.setAttribute('aria-disabled','true');el.title='Link not announced';}});
  const buy=validURL(links.uniswap); $$('[data-buy]').forEach(a=>{if(buy){a.href=buy;a.target='_blank';a.rel='noopener noreferrer';}else{a.href='#tokenomics';a.title='View token details; trading link not announced';}});
  const address=typeof token.contractAddress==='string' && /^0x[0-9a-fA-F]{40}$/.test(token.contractAddress)?token.contractAddress:null;
  const copy=$('#copy-address'), status=$('#contract-status');
  const pending=typeof token.contractPlaceholder==='string'&&token.contractPlaceholder.trim()?token.contractPlaceholder.trim():'Not announced';
  $('#contract-address').textContent=address||pending;copy.disabled=!address;
  copy.addEventListener('click',async()=>{if(!address)return;try{if(!navigator.clipboard)throw Error('Clipboard unavailable');await navigator.clipboard.writeText(address);status.textContent='Contract address copied.';}catch{const t=document.createElement('textarea');t.value=address;t.style.position='fixed';t.style.opacity='0';document.body.append(t);t.select();let ok=false;try{ok=document.execCommand('copy');}catch{}t.remove();status.textContent=ok?'Contract address copied.':'Copy unavailable. Select the address and copy manually.';}});
  const nav=$('#site-nav'), menu=$('.menu-toggle'), navLinks=$('#nav-links'), sections=$$('main > section'), tabs=$$('#nav-links a');
  function toggle(open){navLinks.classList.toggle('open',open);menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Close menu':'Open menu');}
  menu.addEventListener('click',()=>toggle(!navLinks.classList.contains('open')));tabs.forEach(a=>a.addEventListener('click',()=>toggle(false)));document.addEventListener('keydown',e=>{if(e.key==='Escape'&&navLinks.classList.contains('open')){toggle(false);menu.focus();}});
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');let queued=false;let active='';
  function frame(){queued=false;const h=nav.offsetHeight;document.documentElement.style.setProperty('--nav-h',h+'px');const line=h+Math.min(innerHeight*.30,240);let current=sections[0].id;for(const s of sections){if(s.getBoundingClientRect().top<=line)current=s.id;}if(window.scrollY+innerHeight>=document.documentElement.scrollHeight-4&&window.scrollY>0)current=sections.at(-1).id;if(current!==active){active=current;tabs.forEach(a=>{if(a.hash==='#'+active)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});}if(!reduced.matches){const hero=$('.hero'), r=hero.getBoundingClientRect();if(r.bottom>h){const p=Math.max(0,Math.min(1,-(r.top-h)/r.height));$('.hero-sky').style.transform=`translateY(${p*18}px) scale(1.065)`;$('.hero-portrait').style.transform='';$('.hero-building').style.transform=`translateY(${p*8}px)`;}const book=$('.history-book'), hr=$('.history').getBoundingClientRect();if(hr.top<innerHeight&&hr.bottom>h)book.style.transform=`translateY(${Math.max(-12,Math.min(12,(innerHeight/2-hr.top)*.025))}px) rotate(-14deg)`;}else{$('.hero-sky').style.transform='';$('.hero-portrait').style.transform='';$('.hero-building').style.transform='';$('.history-book').style.transform='';}}
  function schedule(){if(!queued){queued=true;requestAnimationFrame(frame);}}
  addEventListener('scroll',schedule,{passive:true});addEventListener('resize',()=>{if(innerWidth>780)toggle(false);schedule();});reduced.addEventListener('change',schedule);if('IntersectionObserver'in window){const obs=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in-view');obs.unobserve(e.target);}}),{threshold:.13});sections.forEach(s=>obs.observe(s));}else sections.forEach(s=>s.classList.add('in-view'));frame();
})();
