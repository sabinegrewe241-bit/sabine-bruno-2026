import pathlib
for n in('weihnachten-2026','for-all'):
    p=pathlib.Path('cloudflare-dist')/n/'index.html'
    s=p.read_text(encoding='utf-8')
    a=s.count('try{throw 0;}catch')
    s=s.replace('try{throw 0;}catch','try{await v23Stage.requestFullscreen();}catch')
    s=s.replace('</body>','<script>if(!document.fullscreenEnabled){var b=document.getElementById("v23Full");if(b)b.style.display="none"}</script></body>',1)
    p.write_text(s,encoding='utf-8');print('vollbild',n,a)
