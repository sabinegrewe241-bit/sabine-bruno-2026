#!/usr/bin/env python3
"""Letzter gemeinsamer Bauschritt der Unterwasserpost, nach Sprachumschalter.
Öffnen (Texte Etwas für euch / Tippen zum Auspacken, langsame Überblendung, Stand 22.12.2026 nach Sabines Wünschen) startet die vorhandene Musik unmittelbar aus dem echten Klick heraus.
Kein Deployment; Quelle nicht überschreiben. Aufruf: python3 paeckchen_start.py [cloudflare-dist]
"""
from pathlib import Path
import re, sys

CSS = r'''<style id="paket-start-css">
html.paket-geschlossen,html.paket-oeffnet{overflow:hidden;overscroll-behavior:none;background:#0d2a35!important}
html.paket-geschlossen body,html.paket-oeffnet body{background:#0d2a35!important;opacity:1!important}
html.paket-geschlossen .shell{visibility:hidden}
#paketStart{position:fixed;z-index:2147483000;inset:0;display:grid;place-items:center;overflow:hidden;background:radial-gradient(ellipse at 50% 44%,#163e49 0%,#0d2934 76%);color:#f5f6f4;font-family:system-ui,sans-serif;direction:ltr;isolation:isolate;touch-action:none;cursor:pointer;transition:opacity 2s ease-in-out;}
#paketStart[data-fassung="all"]{--band:#72bbb7;--schein:#c4eeea;--tief:#328583;--paket:#183945}#paketStart[data-fassung="friend"]{--band:#cba65c;--schein:#f9e5ae;--tief:#947343;--paket:#183945}
#paketStart .paket-sprachen{position:absolute;top:max(14px,env(safe-area-inset-top));left:max(14px,env(safe-area-inset-left));display:flex;gap:4px;direction:ltr}
#paketStart .paket-sprachen button{all:unset;box-sizing:border-box;padding:11px 9px;line-height:1.2;font:650 12px/1.2 system-ui,sans-serif;letter-spacing:.09em;color:#fff;opacity:.55;cursor:pointer;border-bottom:2px solid transparent;min-width:42px;text-align:center;}
#paketStart .paket-sprachen button[aria-pressed=true]{opacity:1;border-color:#fff}
#paketStart .paket-inhalt{display:flex;align-items:center;flex-direction:column;gap:clamp(12px,2.3vh,22px);width:min(100% - 52px,440px);text-align:center;padding:12px 0;box-sizing:border-box;}
#paketStart .paket-jahr{margin:0;color:#afc0c4;font-size:clamp(17px,4vw,22px);font-weight:500;letter-spacing:.055em;}
#paketStart .paket-oeffnen{all:unset;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;gap:clamp(14px,2.5vh,22px);width:100%;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent;}
#paketStart .paket-karte{position:relative;display:grid;place-items:center;width:min(100%,46vh,350px);aspect-ratio:1;background:transparent;overflow:visible;transition:transform 2.2s cubic-bezier(.2,.7,.2,1),opacity 1.1s .5s;}
#paketStart .paket-karte svg{width:100%;height:100%;overflow:visible;color:var(--band);}
#paketStart .paket-deckel{transform-origin:50% 43%;animation:paketLocken 3.6s ease-in-out infinite;}
#paketStart .paket-cta{font-size:clamp(18px,4vw,23px);font-weight:500;letter-spacing:.015em;line-height:1.2;color:#f4f5f5}
#paketStart button:focus-visible{outline:2px solid var(--schein);outline-offset:6px;border-radius:6px}#paketStart .paket-oeffnen:focus-visible .paket-karte{filter:drop-shadow(0 0 12px var(--band))}
#paketStart.is-opening .paket-deckel{animation:paketDeckel 2s cubic-bezier(.3,.55,.25,1) forwards}
#paketStart.is-opening .paket-karte{transform:scale(1.12);opacity:0}
#paketStart::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse at center,var(--band),transparent 64%);opacity:0;transform:scale(.3)}
#paketStart.is-opening::after{animation:paketDurchblick 2.4s ease-out both}
#paketStart.is-opening .paket-jahr,#paketStart.is-opening .paket-cta,#paketStart.is-opening .paket-sprachen{opacity:0;transition:opacity .7s ease}
@keyframes paketDurchblick{0%{transform:scale(.3);opacity:0}40%{opacity:.25}100%{transform:scale(2);opacity:0}}
#paketStart.is-fading{opacity:0;pointer-events:none}
@keyframes paketLocken{0%,72%,100%{transform:translateY(0) rotate(0)}78%{transform:translateY(-3px) rotate(-2deg)}85%{transform:translateY(-2px) rotate(2deg)}92%{transform:translateY(0) rotate(0)}}
@keyframes paketDeckel{0%{transform:translateY(0) rotate(0);opacity:1}70%{opacity:1}100%{transform:translateY(-72px) rotate(-7deg);opacity:0}}
@media(max-height:500px) and (orientation:landscape){#paketStart .paket-inhalt{gap:8px;width:min(80%,650px);padding-top:24px}#paketStart .paket-oeffnen{gap:10px}#paketStart .paket-karte{width:min(44vh,200px);border-radius:17px}#paketStart .paket-cta{font-size:18px}}
@media(prefers-reduced-motion:reduce){#paketStart,#paketStart *,#paketStart::after{animation:none!important;transition:none!important}}
</style>'''
MARKUP = '''<section id="paketStart" data-fassung="FASSUNG" role="dialog" aria-modal="true" aria-labelledby="paketCTA">
<nav class="paket-sprachen" aria-label="Language"></nav><div class="paket-inhalt"><p class="paket-jahr" id="paketJahr">Etwas für euch</p>
<button class="paket-oeffnen" id="paketOeffnen" type="button"><span class="paket-karte"><svg viewBox="0 0 320 320" fill="none" aria-hidden="true"><defs><linearGradient id="paketFoil" x1="0%" x2="100%" y1="0%" y2="100%"><stop offset="0" stop-color="var(--schein)"/><stop offset=".5" stop-color="var(--band)"/><stop offset="1" stop-color="var(--tief)"/></linearGradient><radialGradient id="paketGlow"><stop offset="0" stop-color="var(--band)" stop-opacity=".17"/><stop offset="1" stop-color="var(--band)" stop-opacity="0"/></radialGradient></defs><circle cx="160" cy="174" r="154" fill="url(#paketGlow)"/><g stroke="url(#paketFoil)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="49" y="140" width="222" height="140" rx="11" fill="var(--paket)" fill-opacity=".65"/><path d="M160 141v138M49 213h222" stroke-opacity=".85"/><g class="paket-deckel"><rect x="36" y="116" width="248" height="40" rx="8" fill="var(--paket)"/><path d="M160 116v40"/><path d="M160 116C128 40 89 39 75 63C56 95 112 114 160 116C192 40 231 39 245 63C264 95 208 114 160 116" stroke-width="3"/><path d="M160 116c-12-6-19-13-18-22m18 22c12-6 19-13 18-22"/></g></g></svg></span><span class="paket-cta" id="paketCTA">Tap to unwrap</span></button></div></section>'''
JS = r'''<script id="paket-start-js">
(()=>{
 const gate=document.getElementById('paketStart'),root=document.documentElement,button=document.getElementById('paketOeffnen'),video=document.getElementById('dugongFilm'),shell=document.querySelector('.shell');
 if(!gate||!video||!button){root.classList.remove('paket-geschlossen');return;}
 const all=gate.dataset.fassung==='all';
 const copy={de:['Etwas für euch','Tippen zum Auspacken'],en:['Something for you','Tap to unwrap'],es:['Algo para vosotros','Toca para desenvolver'],no:['Noe til dere','Trykk for å pakke opp'],ar:['حاجة ليكم','اضغط عشان تفتح']};
 const nav=gate.querySelector('.paket-sprachen'),codes=all?['de','en','es','ar']:['de','en','es','no'];
 function update(){const c=typeof lang==='string'&&codes.includes(lang)?lang:'en',t=copy[c];for(const [id,value] of [['paketJahr',t[0]],['paketCTA',t[1]]])document.getElementById(id).textContent=value;gate.querySelector('.paket-inhalt').dir=c==='ar'?'rtl':'ltr';nav.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===c)));document.querySelectorAll('#sprUm button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===c)));}
 for(const code of codes){const b=document.createElement('button');b.type='button';b.dataset.l=code;b.textContent=code.toUpperCase();b.addEventListener('click',()=>{lang=code;render();update()});nav.append(b);}
 let opened=false;video.autoplay=false;video.pause();if(shell)shell.inert=true;update();
 function oeffnen(){
  if(opened)return;opened=true;button.disabled=true;
  // Beide Aufrufe DIREKT im Klick. Nicht erst nach await/Animation: Nutzeraktivierung geht sonst verloren.
  try{if(typeof playing!=='undefined'&&!playing&&typeof v29Toggle==='function')v29Toggle();}catch(e){console.warn('Musikstart',e)}
  try{video.currentTime=0;const promise=video.play();if(promise)promise.catch(e=>console.warn('Filmstart',e));}catch(e){console.warn('Filmstart',e)}
  root.classList.replace('paket-geschlossen','paket-oeffnet');gate.classList.add('is-opening');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
  setTimeout(()=>{gate.classList.add('is-fading');setTimeout(()=>{gate.remove();root.classList.remove('paket-oeffnet');if(shell)shell.inert=false;requestAnimationFrame(()=>window.scrollTo({top:0,behavior:'instant'}));},reduced?0:2100);},reduced?0:700);
 }
 // Ganzer Bildschirm ist die Tippfläche (außer Sprachwahl). pointerup statt nur click: auch bei leicht verrutschtem Finger.
 const nurSprache=e=>e.target.closest&&e.target.closest('.paket-sprachen');
 gate.addEventListener('pointerup',e=>{if(e.pointerType==='mouse'&&e.button!==0)return;if(nurSprache(e))return;oeffnen();});
 gate.addEventListener('click',e=>{if(nurSprache(e))return;oeffnen();});
})();
</script>'''
# Der vorhandene Mobile-Autostart wird bewusst entfernt, sonst startet z.B. die Sprachwahl bereits Musik.
AUTO_ALL = re.compile(r'\(\(\) => \{\s*if\(!document\.body\.classList\.contains\(\'v44-mobile\'\)\)return;\s*let tapped=false,manual=false;[\s\S]*?\n start\(\);\n\}\)\(\);')

def apply(s: str, fassung: str) -> str:
    if 'id="paketStart"' in s:
        raise ValueError('Päckchen-Einstieg bereits vorhanden')
    if s.count('</head>') != 1 or s.count('</body>') != 1 or s.count('<body>') != 1:
        raise ValueError('Unerwartete HTML-Struktur – nicht ändern')
    if fassung == 'friend':
        s,n = re.subn(r'<script id="v47-start-music">[\s\S]*?</script>', '', s)
    else:
        s,n = AUTO_ALL.subn('', s)
    if n != 1:
        raise ValueError(f'{fassung}: alter Ton-Autostart nicht eindeutig ({n})')
    s,n = re.subn(r'(<video id="dugongFilm"[^>]*?)\sautoplay\b',r'\1',s,count=1)
    if n != 1: raise ValueError('Video-Autoplay nicht eindeutig')
    s,n = re.subn(r'else\{v21film\.play\(\)\.catch\(\(\)=>\{\}\);\}', '', s,count=1)
    if n != 1: raise ValueError('Video-Startstelle nicht eindeutig')
    # Vorhandener Tonhinweis ist durch das neue Päckchen überholt.
    s = re.sub(r'<style id="tonhinweis">[\s\S]*?</style><script id="tonhinweis-js">[\s\S]*?</script>', '', s, count=1)
    s = s.replace('</head>', CSS+'<script>document.documentElement.classList.add("paket-geschlossen")</script></head>',1)
    s = s.replace('<body>', '<body>'+MARKUP.replace('FASSUNG',fassung),1)
    s = s.replace('</body>', JS+'</body>',1)
    return s

if __name__=='__main__':
    out=Path(sys.argv[1] if len(sys.argv)>1 else 'cloudflare-dist')
    prepared=[]
    for name,variant in [('weihnachten-2026','friend'),('for-all','all')]:
        p=out/name/'index.html'
        prepared.append((p,apply(p.read_text(encoding='utf-8'),variant)))
    # Beide Fassungen vor Änderung validieren; bei Strukturfehler keine teilweise Version.
    for p,s in prepared:
        p.write_text(s,encoding='utf-8')
        print('Päckchen-Einstieg gebaut:',p)
