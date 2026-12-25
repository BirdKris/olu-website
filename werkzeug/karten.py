import re
src=open('/Users/kris/Development/Projects/meguri/lib/ui/mood_shapes.dart').read()
formen=[''.join(re.findall(r"'([^']*)'",b)) for b in re.findall(r'Mood\.\w+:\s*((?:\s*\'[^\']*\')+)',src)]
assert len(formen)==5
farben=['#8FA3EE','#B9C3F4','#E6DDE9','#F6B5DB','#EFE07A']
form=lambda i:f'<svg viewBox="-3 -3 106 106"><path d="{formen[i]}" fill="{farben[i]}"/></svg>'
ic=lambda d:f'<svg class="strich" viewBox="0 0 24 24"><path d="{d}"/></svg>'
tropfen='M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.500s-3.500-4-4-6.500c-.5 2.500-2 4.900-4 6.500C6 11.100 5 13 5 15a7 7 0 0 0 7 7z'
herz='M19 14c1.490-1.460 3-3.210 3-5.500A5.500 5.500 0 0 0 16.500 3c-1.760 0-3 .5-4.500 2-1.500-1.500-2.740-2-4.500-2A5.500 5.500 0 0 0 2 8.500c0 2.300 1.500 4.050 3 5.500l7 7Z'
smile='M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M8 14s1.500 2 4 2 4-2 4-2 M9 9h.01 M15 9h.01'
def kurve(p):
    d=f'M{p[0][0]} {p[0][1]}'
    for i in range(len(p)-1):
        a=p[max(i-1,0)];b=p[i];c=p[i+1];e=p[min(i+2,len(p)-1)]
        d+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]} {c[1]}'
    return d
stimmung=f'<div class="form">{form(3)}</div><b class="mitte">Gut</b><div class="wahl">'+''.join(f'<i{" class=an" if i==3 else ""}>{form(i)}</i>' for i in range(5))+'</div>'
periode=f'<b class="zeile"><i class="feld">{ic(tropfen)}</i>Periode</b><div class="chips">'+''.join(f'<i{" class=an" if t=="Mittel" else ""}>{t}</i>' for t in ['Keine','Schmierblutung','Leicht','Mittel','Stark'])+'</div>'
# Temperatur: 28 Tage auf 320 Breite, 0 Grad Abweichung bei y=100
X=lambda t:round(t/28*320,1)
w=[(0,.02),(2,-.06),(4,.01),(6,-.07),(8,-.03),(10,-.1),(12,-.05),(14,-.13),(16,.02),(18,.2),(20,.29),(22,.31),(24,.33),(26,.24),(28,.03)]
pt=[(X(t),round(100-v*190,1)) for t,v in w]
baender=''.join(f'<rect x="{X(a)}" width="{X(b)-X(a):.1f}" height="150" fill="{f}" opacity=".3"/>' for a,b,f in [(0,5,'#7F9CEB'),(5,13,'#EE88C2'),(13,16,'#6FBF7E'),(16,25,'#F2862F'),(25,28,'#C4622B')])
temp=f'''<span>Hauttemperatur</span><b class="wert">+0,31 °C</b><span>Etwas höher als sonst</span><svg class="unten" viewBox="0 0 320 150" preserveAspectRatio="none">{baender}<path d="M0 100H320" stroke="#5FB4F2" stroke-width="2" stroke-dasharray="4 5"/><path d="{kurve(pt)}" fill="none" stroke="#FEF4EC" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg><em style="left:{22/28*100:.1f}%"></em>'''
tage='<i></i>'+''.join('<i class="%s">%d</i>'%('p' if 6<=d<=10 else 'heute' if d==17 else 'es' if d==20 else 'ov' if 15<=d<=21 else '',d) for d in range(1,32))
monat='<div class="monat">'+''.join(f'<b>{t}</b>' for t in 'Mo Di Mi Do Fr Sa So'.split())+tage+'</div>'
e=[(0,112),(20,117),(55,96),(95,68),(135,40),(165,26),(200,38),(240,58),(285,84),(320,104)]
k=kurve(e)
energie=f'<span>Heute</span><b class="wert blau">steigend</b><svg class="unten" viewBox="0 0 320 170" preserveAspectRatio="none"><defs><linearGradient id="ev" x2="0" y2="1"><stop stop-color="#2B50E5" stop-opacity=".38"/><stop offset="1" stop-color="#2B50E5" stop-opacity=".04"/></linearGradient></defs><path d="{k}V170H0Z" fill="url(#ev)"/><path d="{k}" fill="none" stroke="#2B50E5" stroke-width="5"/></svg><em style="left:42.2%"></em>'
symptome='<dl>'+''.join(f'<dt><i style="background:{f}"></i>{a}</dt><dd>{b}</dd>' for a,b,f in [('Energiegeladen','Rund um den Eisprung','#A8D8A0'),('Angst','Vor der Periode','#EBC3AA'),('Krämpfe','Während der Periode','#8FA8F0')])+'</dl>'
teilen=''.join(f'<div class="schalter"><i class="feld">{ic(d)}</i><b>{t}</b><u{" class=an" if an else ""}></u></div>' for d,t,an in [(smile,'Stimmung teilen',1),(herz,'GV im Kalender zeigen',0)])
tipps=f'<b class="zeile"><i class="feld">{ic(herz)}</i>So kannst du Mia heute unterstützen</b><ul>'+''.join(f'<li>{t}</li>' for t in ['Gemeinsam etwas Neues planen','Zum Sport oder Spaziergang mitkommen','Bei neuen Ideen mitmachen'])+'</ul>'
K=[('stimmung',stimmung,'Wie geht es dir heute?','Deine Stimmung hältst du mit einem Fingertipp fest.','Fünf Stimmungen zur Auswahl, gewählt ist Gut'),
('temperatur',temp,'Deine Temperatur','Misst deine Apple Watch sie nachts, siehst du in Olu, wie sie nach dem Eisprung steigt.','Kurve der Hauttemperatur über einen Zyklus, nach dem Eisprung höher als sonst'),
('periode',periode,'Deine Periode','Hast du einen Tag vergessen, trägst du ihn einfach nach.','Auswahl von Keine bis Stark, gewählt ist Mittel'),
('kalender',monat,'Was kommt als Nächstes?','Olu schätzt deinen Eisprung und deine nächste Periode.','Kalender mit Periode vom 6. bis 10. und geschätztem Eisprung am 20.'),
('energie',energie,'Deine Energie','Der ungefähre Verlauf über den ganzen Zyklus.','Kurve der Energie, am höchsten rund um den Eisprung'),
('symptome',symptome,'Deine Symptome','Olu zeigt dir, wann im Zyklus sie bei dir auftreten.','Energiegeladen rund um den Eisprung, Angst vor der Periode, Krämpfe während der Periode'),
('teilen',teilen,'Teile nur, was du möchtest','Auf dem iPhone deiner Partnerperson ist nur zu sehen, was du freigibst.','Stimmung teilen ist an, GV im Kalender zeigen ist aus'),
('tipps',tipps,'Auf dem zweiten iPhone','Deine Partnerperson sieht deine Phase und bekommt Ideen für den Tag.','Drei Tipps, zum Beispiel gemeinsam etwas Neues planen')]
li=''.join(f'''      <li>
        <h3>{t}</h3>
        <p>{p}</p>
        <div class="kachel {n}" role="img" aria-label="{a}"><div aria-hidden="true">{x}</div></div>
      </li>
''' for n,x,t,p,a in K)
h=open('index.html').read()
a=h.index('>',h.index('<ul class="karussell"'))+2; b=h.index('    </ul>\n  </section>',a)
h=h[:a]+li+h[b:]
open('index.html','w').write(h)
c=open('style.css').read()
c=c.replace(".telefon{margin:0 auto;border-bottom:0;border-radius:46px 46px 0 0;aspect-ratio:300/440}\n","")
c=c.replace('.karussell li{','.karussell>li{').replace('.karussell li:nth','.karussell>li:nth').replace('.karussell p{','.karussell>li>p{')
a=c.index('.karussell div{');b=c.index('button:focus-visible,.karussell')
c=c[:a]+'''/* Kacheln: Ausschnitte aus Olu, nachgezeichnet */
.kachel{position:relative;flex:1;min-height:292px;padding:20px;background:#fff;border-radius:22px;overflow:hidden;font-size:16px;line-height:1.35}
.kachel>div{height:100%;display:flex;flex-direction:column;justify-content:center}
.kachel i{font-style:normal}
.kachel b{font-weight:600}
.kachel svg{display:block}
.strich{width:22px;fill:none;stroke:var(--tinte);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.feld{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:13px;background:var(--rosa)}
.zeile{display:flex;align-items:center;gap:12px;font-size:18px;line-height:1.25}
.form{width:142px;margin:0 auto}
.mitte{text-align:center;font:700 26px/1 Gabarito!important;margin:8px 0 18px}
.wahl{display:grid;grid-template-columns:repeat(5,1fr);gap:7px}
.wahl i{display:grid;place-items:center;height:50px;border-radius:15px;background:var(--creme)}
.wahl svg{width:27px}
.wahl .an{background:var(--tinte)}
.chips{display:flex;flex-wrap:wrap;gap:9px;margin-top:20px}
.chips i{padding:11px 17px;border-radius:99px;background:var(--creme);font-weight:600}
.chips .an{background:var(--blau);color:#fff}
.temperatur{background:var(--tinte);color:var(--creme)}
.temperatur>div,.energie>div{justify-content:flex-start}
.kachel .wert{font:700 40px/1.1 Gabarito}
.wert.blau{background:none;color:var(--blau)}
.unten{position:absolute;left:0;bottom:0;width:100%;height:158px}
.kachel em{position:absolute;width:20px;height:20px;border-radius:50%;background:#fff;border:6px solid var(--tinte);translate:-50% 50%}
.temperatur em{bottom:114.700px;background:var(--rosa);border-color:var(--creme);border-width:4px}
.energie em{bottom:120.800px}
.monat{display:grid;grid-template-columns:repeat(7,1fr);gap:5px 3px;text-align:center;font-size:15px;font-weight:600;justify-items:center}
.monat b{font-size:13px;color:#4A5080}
.monat i{display:grid;place-items:center;width:35px;height:35px;border-radius:50%}
.monat .p{background:var(--rosa)}
.monat .ov,.monat .es{background:#D8EDD4}
.monat .es{box-shadow:inset 0 0 0 3px var(--blau)}
.monat .heute{background:var(--blau);color:#fff}
.symptome dl{margin:0}
.symptome dt{display:flex;align-items:center;gap:12px;font-weight:600;font-size:19px}
.symptome dt i{width:16px;height:16px;border-radius:50%}
.symptome dd{margin:2px 0 20px 28px;color:#4A5080}
.symptome dd:last-child{margin-bottom:0}
.schalter{display:flex;align-items:center;gap:12px;padding:20px 0}
.schalter+.schalter{border-top:1px solid #14194a1f}
.schalter b{flex:1;font-size:17px}
.schalter u{position:relative;flex:none;width:52px;height:31px;border-radius:99px;background:#DDD6E2}
.schalter u:after{content:"";position:absolute;left:3px;top:3px;width:25px;height:25px;border-radius:50%;background:#fff}
.schalter .an{background:var(--blau)}
.schalter .an:after{left:24px}
.tipps ul{display:grid;gap:12px;margin-top:20px}
.tipps li{position:relative;padding-left:22px}
.tipps li:before{content:"";position:absolute;left:0;top:.42em;width:10px;height:10px;border-radius:50%;background:var(--rosa)}
'''+c[b:]
open('style.css','w').write(c)
