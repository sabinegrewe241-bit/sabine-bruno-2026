import re,pathlib
O=pathlib.Path('cloudflare-dist')
N=r'Sabine (?:&amp;|&|y|og) Bruno'
def fix(p):
    s=p.read_text(encoding='utf-8');a=s
    s=s.replace('<div class="foot"><span><b>Sabine &amp; Bruno</b></span>','<div class="foot"><span></span>')
    s=re.sub(r'(\\?"sign\\?": ?\\?"[^"\\]*?) · (?:Sabine (?:&|y) Bruno|سابينه وبرونو)',r'\1',s)
    s=re.sub(r' – (?:für|for|para|til) Sabine (?:&|y) Bruno','',s)
    for x,y in (('Eine Weihnachtsgeschichte für Sabine und Bruno und Freunde','Eine Weihnachtsgeschichte für euch'),('A Christmas story for Sabine and Bruno and friends','A Christmas story for you'),('Un cuento de Navidad para Sabine y Bruno y amigos','Un cuento de Navidad para vosotros'),('En julefortelling for Sabine og Bruno og venner','En julefortelling til dere'),('حكاية لسابينه وبرونو والأصدقاء','حكاية ليكم')):
        s=s.replace(x,y)
    s=s.replace('content="Sabine &amp; Bruno · Weihnachten 2026"','content="Weihnachten 2026"').replace('content="Sabine &amp; Bruno · Unterwasserpost 2026"','content="Unterwasserpost 2026"')
    s=s.replace('Unterwasserpost von Sabine &amp; Bruno – Sabine &amp; Bruno · Weihnachten 2026','Unterwasserpost 2026')
    if s!=a:p.write_text(s,encoding='utf-8');print('entschlackt',p)
for n in('weihnachten-2026','for-all'):fix(O/n/'index.html')
