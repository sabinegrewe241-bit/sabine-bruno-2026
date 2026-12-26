const $=id=>document.getElementById(id);
const TEXTE=/*TEXTE*/{};
function pickLang(){
 try{const q=(new URLSearchParams(location.search).get('lang')||'').toLowerCase();if(TEXTE[q])return q;}catch(e){}
 const choices=[...(navigator.languages||[]),navigator.language].filter(Boolean);
 for(const tag of choices){
  const code=tag.toLowerCase().split(/[-_]/)[0];
  if(code==='nb'||code==='nn'||code==='no')return 'no';
  if(code==='de'||code==='es'||code==='en'||code==='ar')return code;
 }
 return 'en';
}
let lang=pickLang();
const finish14=$('v14Final');
const v22Button=$('v22Music');

// Film
const v21film=document.getElementById('dugongFilm');v21film.muted=true;if(matchMedia('(prefers-reduced-motion: reduce)').matches){v21film.removeAttribute('autoplay');v21film.pause();}else{v21film.play().catch(()=>{});}
(()=>{const v=document.getElementById('dugongFilm');if(!v)return;function focus(){const t=v.currentTime;const p=t<4.8?35:t<6.2?35+(t-4.8)/1.4*48:t<11.1?83:t<12.5?83-(t-11.1)/1.4*48:35;v.style.setProperty('--v30-focus',p+'%');}v.addEventListener('timeupdate',focus);v.addEventListener('seeked',focus);focus();})();
// Musik
let lounge=null,playing=false;
function v22Label(){const l=TEXTE[lang];for(const b of [v22Button,$('v24MusicEnd')]){if(!b)continue;b.textContent=playing?l.musicOff:l.musicOn;b.setAttribute('aria-pressed',String(playing));}}
function makeLounge(){
 const C=new (window.AudioContext||window.webkitAudioContext)(), out=C.createGain(), comp=C.createDynamicsCompressor();out.gain.value=.85;out.connect(comp).connect(C.destination);
 const music=C.createGain(),sea=C.createGain(),water=C.createGain(),finale=C.createGain();[music,sea,water,finale].forEach(g=>{g.gain.value=0;g.connect(out)});
 const sr=C.sampleRate, b=C.createBuffer(2,sr*12,sr);for(let ch=0;ch<2;ch++){let a=b.getChannelData(ch),p=0;for(let i=0;i<a.length;i++){p=.96*p+.04*(Math.random()*2-1);a[i]=p*4;}}
 const surf=C.createBufferSource(), sf=C.createBiquadFilter(), swell=C.createGain();surf.buffer=b;surf.loop=true;sf.type='lowpass';sf.frequency.value=740;surf.connect(sf).connect(swell).connect(sea);swell.gain.value=.25;const lfo=C.createOscillator(),lg=C.createGain();lfo.frequency.value=.13;lg.gain.value=.14;lfo.connect(lg).connect(swell.gain);lfo.start();surf.start();
 const noise=C.createBuffer(1,sr,sr);let a=noise.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1;
 function tone(t,f,d,v,dest,type='sine',attack=.02,slide=0){const o=C.createOscillator(),g=C.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(slide)o.frequency.exponentialRampToValueAtTime(f*slide,t+d);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(Math.max(.0002,v),t+attack);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(dest);o.start(t);o.stop(t+d+.03);}
 function hat(t,v,d,fr){let o=C.createBufferSource(),f=C.createBiquadFilter(),g=C.createGain();o.buffer=noise;f.type='highpass';f.frequency.value=fr;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(f).connect(g).connect(music);o.start(t);o.stop(t+d);}
 const hz=n=>440*Math.pow(2,(n-69)/12), chords=[[57,60,64,67,71],[53,57,60,64,67],[60,64,67,71,74],[55,59,62,65,69]], roots=[45,41,48,43], beat=60/100;let step=0,next=C.currentTime+.12;
 function tick(){while(next<C.currentTime+.18){let k=step%16,bar=Math.floor(step/16)%4, chord=chords[bar],t=next;
 if(k%4===0)tone(t,105,.27,.25,music,'sine',.004,.43);
 if(k%4===2){hat(t,.044,.095,6500);tone(t,hz(roots[bar]),.29,.115,music,'sine',.02);}
 if(k===4||k===12)hat(t,.027,.12,1900);
 if(k===0||k===7||k===10){chord.forEach((n,j)=>{tone(t+j*.009,hz(n),.85,.045,music,'sine',.012);tone(t+j*.009,hz(n)*2,.36,.006,music,'sine',.008);});}
 if(k===0)chord.forEach(n=>{tone(t,hz(n),beat*4.05,.035,music,'sine',.16);tone(t,hz(n),beat*4.05,.027,finale,'triangle',.65);tone(t,hz(n+12),beat*4.05,.012,finale,'sine',.75);});
 if(k===3||k===11||k===14)tone(t,hz(chord[(k+bar)%chord.length]+12),.55,.035,music,'sine',.018);
 if(k%3===0){let f=230+Math.random()*650;tone(t,f,.13,.025,water,'sine',.012,1.65);}
 step++;next+=beat/4;}}
 let timer=setInterval(tick,55);tick();
 function mix(){let p=Math.max(0,Math.min(1,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))),el=document.getElementById('v14Final'),f=el?Math.max(0,Math.min(1,(innerHeight-el.getBoundingClientRect().top)/innerHeight)):Math.max(0,(p-.8)*5),t=C.currentTime;music.gain.setTargetAtTime(.86+.10*p+.04*f,t,.15);sea.gain.setTargetAtTime(.12*(1-p)+.015,t,.65);water.gain.setTargetAtTime(.18*(1-p)**2,t,.65);finale.gain.setTargetAtTime(finish14.classList.contains('in-view')?.85*f:0,t,.85);}
 window.addEventListener('scroll',mix,{passive:true});mix();return {C,mix};}
async function v29Toggle(){try{if(!lounge)lounge=makeLounge();if(playing){await lounge.C.suspend();playing=false;}else{await lounge.C.resume();playing=true;lounge.mix();}v22Label();}catch(e){console.error(e);}}
[v22Button,$('v24MusicEnd')].forEach(b=>b&&b.addEventListener('click',v29Toggle));
document.addEventListener('visibilitychange',()=>{if(lounge&&playing){if(document.hidden)lounge.C.suspend();else lounge.C.resume();}});
window.addEventListener('pagehide',()=>{if(lounge)lounge.C.suspend();});


// Vollbild

const v23Stage=document.querySelector('.v20-stage'),v23Full=$('v23Full'),v23Exit=$('v23Exit');
function v23Label(){const l=TEXTE[lang],active=!!document.fullscreenElement||v23Stage.classList.contains('v23-expanded');v23Full.textContent=active?l.exit:l.full+' ⛶';v23Full.setAttribute('aria-pressed',String(active));v23Exit.setAttribute('aria-label',l.exit);}
function v23Fit(){if(innerWidth<=850||document.fullscreenElement||v23Stage.classList.contains('v23-expanded'))return;const top=v23Stage.getBoundingClientRect().top+scrollY;const h=Math.max(270,innerHeight-top-50);document.querySelector('.shell').style.setProperty('--v23-limit',(2*h)+'px');}
async function v23Close(){if(document.fullscreenElement)await document.exitFullscreen().catch(()=>{});v23Stage.classList.remove('v23-expanded');v23Label();}
v23Full.addEventListener('click',async()=>{if(document.fullscreenElement||v23Stage.classList.contains('v23-expanded'))return v23Close();try{await v23Stage.requestFullscreen();}catch(e){v23Stage.classList.add('v23-expanded');}v23Label();});v23Exit.addEventListener('click',v23Close);document.addEventListener('fullscreenchange',v23Label);document.addEventListener('keydown',e=>{if(e.key==='Escape'&&v23Stage.classList.contains('v23-expanded'))v23Close();});v23Stage.querySelectorAll('.xmas-actions a').forEach(a=>a.addEventListener('click',()=>{if(document.fullscreenElement||v23Stage.classList.contains('v23-expanded'))v23Close();},{capture:true}));
window.addEventListener('resize',v23Fit);window.addEventListener('load',v23Fit);if(document.fonts)document.fonts.ready.then(v23Fit);

// Layout

(() => {
 const header=document.querySelector('.top'),stage=document.querySelector('.v20-stage');
 const fit=()=>{
   const r=header.getBoundingClientRect(),root=document.documentElement;
   root.style.setProperty('--v33-stage-top',Math.round(r.bottom+scrollY)+'px');
   root.style.setProperty('--v42-inset-left',r.left+'px');
   root.style.setProperty('--v42-inset-right',(innerWidth-r.right)+'px');
 };
 if ('ResizeObserver' in window) new ResizeObserver(fit).observe(header);
 addEventListener('resize',fit,{passive:true}); fit();
})();


(() => {
 const mq=matchMedia('(max-width:850px), (pointer:coarse) and (hover:none) and (max-width:1000px)');
 const top=document.querySelector('.shell .top'), stage=document.querySelector('.v20-stage'),
       lower=stage.querySelector('.v23-bottom'), full=document.getElementById('v23Full'), music=document.getElementById('v22Music');
 const anchor=el=>{const x=document.createComment('layout anchor');el.before(x);return x;};
 const h=anchor(top),l=anchor(lower),f=anchor(full),m=anchor(music);
 const after=document.createElement('section');after.className='v44-after';after.hidden=true;stage.after(after);
 function layout(){
  const mobile=mq.matches;
  document.body.classList.toggle('v44-mobile',mobile);
  if(mobile){after.append(top);stage.append(music,full);}
  else{h.after(top);l.after(lower);m.after(music);f.after(full);}
  after.hidden=!mobile;
 }
 mq.addEventListener('change',layout);layout();
})();

// Schalter nach unten

(()=>{
 const stage=document.querySelector('.v20-stage');
 const next=document.querySelector('.v12-reflection');
 next.id='v62Next';
 const button=document.createElement('button');
 button.type='button';
 button.className='v62-down';
 button.setAttribute('aria-controls',next.id);
 button.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg>';
 button.addEventListener('click',()=>{
  next.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
 });
   stage.append(button);
 button.setAttribute('aria-label',TEXTE[lang].scroll);window.v62Button=button;
})();

// Text

function styleQuestion(){
 const intro=$('reflectIntro'),text=intro.textContent,end=text.search(/[?\u061F]/);
 if(end<0)return;
 const lead=document.createElement('span');
 lead.className='v63-first';
 lead.textContent=text.slice(0,end+1);
 intro.replaceChildren(lead,' ',text.slice(end+1).trim());
}
function render(){
 const T=TEXTE[lang];
 document.documentElement.lang=lang==='no'?'nb':lang==='ar'?'ar-EG':lang;
 document.documentElement.dir=lang==='ar'?'rtl':'ltr';
 $('eyebrow').innerHTML='<span class="ey-main">Sabine &amp; Bruno</span><span class="ey-date">'+T.header+'</span>';
 document.title=T.header+' | Sabine & Bruno';
 $('brandtext').textContent=T.brand;
 const byline=document.createElement('span');byline.className='v54-byline';byline.textContent=T.byline;
 $('xmasKicker').replaceChildren(T.kicker,' ',byline);
 $('xmasTitle').textContent=T.hero;
 $('xmasLocation').textContent=T.location;
 $('xmasGreeting').textContent=T.greet;
 if(document.body.classList.contains('v44-mobile')){
  const coda=document.createElement('span');coda.className='v59-coda';coda.textContent=T.capSecond;
  $('v23StoryLine').replaceChildren(T.capFirst,' ',coda);
 }else $('v23StoryLine').textContent=T.story;
 $('xmasGiftLink').textContent=T.gift;
 $('giftHint').textContent=T.hint;
 $('v19GiftTeaser').textContent=T.teaser;
 $('giftTitle').textContent=T.giftTitle;
 $('giftStory').innerHTML=T.giftStory.map(p=>'<p>'+p+'</p>').join('')+'<p class="gift-sign">'+T.sign+'</p>';
 const p=document.createElement('p');p.className='gift-author';const d=document.createElement('span');d.className='gift-dedication';d.textContent=T.dedication;const sign=document.createElement('span');sign.className='gift-signature';sign.innerHTML="<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 640 174\" role=\"img\" aria-label=\"CHAT GIPITI\"><g fill=\"none\" stroke=\"#292824\" stroke-width=\"2.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M75 26C65 13 43 12 29 23C11 37 9 64 22 82C35 101 60 104 79 87L130 54M82 17V49M132 17V99\"/><path d=\"M148 99L187 17L226 99M164 65L187 17M190 44L216 99\"/><path d=\"M231 17H290M260.5 17V99\"/><path d=\"M383 29C370 14 347 12 331 25C312 40 310 66 324 84C339 103 368 104 386 87V60H356\"/><path d=\"M407 17V99M430 99V17H454C474 17 487 25 487 39C487 54 474 61 454 61H430M495 17V99M509 17H568M538.5 17V99M589 17V99\"/><path d=\"M176 136L332 116M176 136C249 131 293 137 328 157L373 88\" stroke-width=\"2.15\"/></g><circle cx=\"343\" cy=\"116\" r=\"3\" fill=\"#292824\"/></svg>";p.append(d,sign);$('giftStory').appendChild(p);
 $('v22Back').textContent=T.back;$('v22Forward').textContent=T.forward;
 $('reflectLabel').textContent=T.label;$('reflectTitle').textContent=T.title;$('reflectIntro').textContent=T.intro;$('reflectLast').textContent=T.last;
 $('reflectQuestions').replaceChildren(...T.questions.map(q=>{const a=document.createElement('p');a.textContent=q;return a;}));
 styleQuestion();
 $('finalKicker').textContent=T.finalKicker;$('finalTitle').textContent=T.finalTitle;$('finalWish').textContent=T.finalWish;
 $('footright').textContent=T.foot;
 if(window.v62Button)window.v62Button.setAttribute('aria-label',T.scroll);
 v22Label();v23Label();
 requestAnimationFrame(v23Fit);
}
const mobileQuery=matchMedia('(max-width:850px), (pointer:coarse) and (hover:none) and (max-width:1000px)');
mobileQuery.addEventListener('change',()=>requestAnimationFrame(render));

// Start
$('xmasGiftLink').addEventListener('click',e=>{e.preventDefault();const g=$('xmasGift');g.open=true;g.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});});
render();

(() => {
 if(!document.body.classList.contains('v44-mobile'))return;
 let tapped=false,manual=false;
 function start(){
  if(playing||manual||document.hidden)return;
  try{
   if(!lounge)lounge=makeLounge();
   lounge.C.resume().then(()=>{
    if(manual||lounge.C.state!=='running')return;
    if(document.hidden){lounge.C.suspend().catch(()=>{});return;}
    playing=true;lounge.mix();v22Label();
   }).catch(()=>{});
  }catch(e){}
 }
 document.addEventListener('click',event=>{
  if(tapped||!event.isTrusted)return;
  tapped=true;
  if(event.target.closest('#v22Music,#v24MusicEnd')){manual=true;return;}
  start();
 },{capture:true});
 document.addEventListener('visibilitychange',()=>{if(!tapped&&!document.hidden)start();});
 start();
})();

// Feuerwerk
const sky=$('sparkSky'),skyCtx=sky.getContext('2d'),quiet=matchMedia('(prefers-reduced-motion: reduce)');
let skyInView=false,skyFrame=0,skyStart=0;
const bursts=[
 [0,.5,.20,1,0],[.5,.20,.25,.72,1],[.85,.79,.18,.9,2],
 [1.35,.35,.12,.66,3],[1.7,.64,.26,.95,0],[2.25,.84,.30,.68,1],
 [2.8,.18,.21,.78,2],[3.3,.55,.16,1.1,0],[3.5,.32,.28,.84,3],
 [3.65,.74,.28,.83,1],[3.9,.51,.30,.96,2],[4.4,.50,.12,1.23,0]
];
const palette=[['255,226,146','255,245,219'],['111,245,236','217,255,255'],['255,160,169','255,234,217'],['178,159,255','246,220,255']];
function hash(x){const h=Math.sin(x*92.73+14.31)*43758.5453;return h-Math.floor(h);}
function paint(time,still=false){
 if(!skyCtx)return;
 const w=sky.clientWidth,h=sky.clientHeight,dpr=Math.min(devicePixelRatio||1,2);
 if(!w||!h)return;
 if(sky.width!==Math.round(w*dpr)||sky.height!==Math.round(h*dpr)){sky.width=Math.round(w*dpr);sky.height=Math.round(h*dpr);}
 const c=skyCtx,t=still?4.7:((time-skyStart)/1000)%8.2,skyHeight=Math.min(h*.60,w<600?320:480);
 c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,w,h);c.lineCap='round';
 for(let i=0;i<90;i++){const x=hash(i+201)*w,y=hash(i+991)*skyHeight,alpha=.14+.25*(still?.5:(1+Math.sin(t*2.7+i))*.5);c.fillStyle='rgba(255,235,194,'+alpha+')';c.fillRect(x,y,1+hash(i+611),1+hash(i+611));}
 for(let k=0;k<bursts.length;k++){
  const [offset,px,py,scale,pal]=bursts[k], age=t-offset, x=px*w,y=py*skyHeight+30;
  if(age<0||age>2.65)continue;
  const life=Math.min(1,age/2.5),ease=1-Math.pow(1-Math.min(age/1.8,1),2.05),base=Math.min(w*.31,177)*scale;
  const glow=c.createRadialGradient(x,y,0,x,y,base*(.55+ease*.52));
  glow.addColorStop(0,'rgba('+palette[pal][0]+','+(.42*Math.exp(-age*2.05))+')');glow.addColorStop(1,'transparent');
  c.fillStyle=glow;c.fillRect(x-base*1.1,y-base*1.1,base*2.2,base*2.2);
  for(let j=0;j<68;j++){
   const h1=hash(k*101+j),h2=hash(j*207+k+3),a=j*Math.PI*2/68+(h1-.5)*.11;
   const r=base*(.52+h1*.51)*ease,f=age*age*(16+h2*13),xx=x+Math.cos(a)*r,yy=y+Math.sin(a)*r+f;
   const trail=base*(.09+h2*.15)*Math.max(.15,1-life),p=Math.min(1,1.22*Math.max(0,1-life)**.88), flicker=still?1:.73+.27*Math.sin(age*15+j*11);
   const ex=xx-Math.cos(a)*trail,ey=yy-Math.sin(a)*trail-f*.11;
   const grad=c.createLinearGradient(ex,ey,xx,yy);
   grad.addColorStop(0,'transparent');grad.addColorStop(1,'rgba('+palette[pal][j%4===0?1:0]+','+p*flicker+')');
   c.lineWidth=1.05+h2*1.5;c.strokeStyle=grad;c.beginPath();c.moveTo(ex,ey);c.lineTo(xx,yy);c.stroke();
   if(j%3===0){c.fillStyle='rgba(255,249,221,'+p*flicker+')';c.fillRect(xx,yy,.9+h1,.9+h1);}
  }
 }
}
function cycle(ts){skyFrame=0;if(!skyInView||document.hidden||quiet.matches)return;if(!skyStart)skyStart=ts;paint(ts);skyFrame=requestAnimationFrame(cycle);}
function syncSky(){
 if(skyFrame){cancelAnimationFrame(skyFrame);skyFrame=0;}
 skyStart=0;
 if(skyInView&&!document.hidden){if(quiet.matches)paint(0,true);else skyFrame=requestAnimationFrame(cycle);}
}
let finaleTimer=0,atBottom=false;
function applyFinale(active){
 if(skyInView===active)return;
 skyInView=active;
 finish14.classList.toggle('in-view',active);
 syncSky();
 if(!active&&skyCtx)skyCtx.clearRect(0,0,sky.width,sky.height);
 if(lounge&&playing)lounge.mix();
}
function armFinale(){
 clearTimeout(finaleTimer);
 if(!atBottom||document.hidden){applyFinale(false);return;}
 if(!skyInView)finaleTimer=setTimeout(()=>{
  const r=$('revealFinale').getBoundingClientRect();
  if(atBottom&&!document.hidden&&r.bottom<=innerHeight&&r.top>=0)applyFinale(true);
 },420);
}
new IntersectionObserver(es=>{
 atBottom=es.some(e=>e.isIntersecting&&e.intersectionRatio>=.99);
 armFinale();
},{threshold:[0,1]}).observe($('revealFinale'));
document.addEventListener('visibilitychange',armFinale);quiet.addEventListener?.('change',syncSky);
window.addEventListener('resize',()=>{if(skyInView&&quiet.matches)paint(0,true);});


