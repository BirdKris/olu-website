"""Macht aus den Zeichnungen der App die Datei blumen.js.

Aufruf: python3 blumen.py <Ordner assets/motifs> <Zieldatei>
Teilt die Pflanzen so auf wie lib/ui/onboarding/story_plants.dart in der App.
"""
import html, json, pathlib, re, subprocess, sys, tempfile

names = ['menstruation', 'follicular', 'ovulation', 'luteal_early', 'luteal_late']
svgs = [pathlib.Path(sys.argv[1], n + '.svg').read_text() for n in names]
JS = r'''
const box=(pts)=>{let l=1e9,t=1e9,r=-1e9,b=-1e9;for(const [x,y] of pts){l=Math.min(l,x);t=Math.min(t,y);r=Math.max(r,x);b=Math.max(b,y)}return [l,t,r,b]};
const NS='http://www.w3.org/2000/svg';
function shape(svg,d,m,c,rule){
  const p=document.createElementNS(NS,'path');p.setAttribute('d',d);if(rule)p.setAttribute('fill-rule',rule);svg.appendChild(p);
  const n=300,L=p.getTotalLength(),pts=[];for(let i=0;i<=n;i++){const q=p.getPointAtLength(L*i/n);pts.push([m.a*q.x+m.c*q.y+m.e,m.b*q.x+m.d*q.y+m.f])}
  const f=document.createElementNS(NS,'path');const k=d.slice(1).search(/[Mm]/);f.setAttribute('d',k<0?d:d.slice(0,k+1));svg.appendChild(f);
  const h=f.getPointAtLength(f.getTotalLength()/2);
  return {p,d,m,c,rule,b:box(pts),on:[m.a*h.x+m.c*h.y+m.e,m.b*h.x+m.d*h.y+m.f]};
}
function moved(svg,s,dx,dy,k=1){const x=(s.b[0]+s.b[2])/2,y=(s.b[1]+s.b[3])/2;
  return shape(svg,s.d,new DOMMatrix().translate(x+dx,y+dy).scale(k).translate(-x,-y).multiply(s.m),s.c,s.rule)}
const inside=(s,[x,y])=>{const q=new DOMPoint(x,y).matrixTransform(s.m.inverse());const o=s.p.ownerSVGElement.createSVGPoint();o.x=q.x;o.y=q.y;return s.p.isPointInFill(o)};
function plant(shapes,feet={}){
  const B=shapes.map(s=>s.b).reduce((a,b)=>[Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.max(a[2],b[2]),Math.max(a[3],b[3])]);
  const H=B[3]-B[1],parts=[];
  shapes.forEach((s,i)=>{const below=parts.filter(p=>!p.l&&inside(p.s,s.on)).pop();
    parts.push({s,f:below?below.f:feet[i]||[(s.b[0]+s.b[2])/2,s.b[3]],a:below?below.a:.4*(B[3]-s.b[3])/H,l:below?below.l:(s.b[3]-s.b[1])>H*.5})});
  const r=(x,n=2)=>+x.toFixed(n);
  return {b:B.map(x=>r(x)),t:parts.map(({s,f,a,l})=>({d:s.d.replace(/\s+/g,' '),m:[s.m.a,s.m.b,s.m.c,s.m.d,s.m.e,s.m.f].map(x=>r(x,5)),c:s.c,...(s.rule?{e:1}:{}),f:f.map(x=>r(x)),a:r(a,3),l:+l}))};
}
const out={pflanzen:[],blueten:[]};
[...document.querySelectorAll('svg')].forEach((svg,n)=>{
  const all=[...svg.querySelectorAll('path')].filter(p=>!p.closest('defs')).map(p=>{
    let m=new DOMMatrix();for(let e=p;e!==svg;e=e.parentNode){const c=e.transform.baseVal.consolidate();if(c)m=new DOMMatrix([c.matrix.a,c.matrix.b,c.matrix.c,c.matrix.d,c.matrix.e,c.matrix.f]).multiply(m)}
    const f=p.closest('[fill]');return shape(svg,p.getAttribute('d'),m,f?f.getAttribute('fill'):'#000000',p.getAttribute('fill-rule'))});
  const I=new DOMMatrix();
  const set=[
    ()=>[...all.slice(1,6),shape(svg,'M187 500H205V592H187Z',I,all[1].c),moved(svg,all[0],-10,-62)],
    ()=>all,
    ()=>all.filter((_,i)=>!(i>=5&&i<=7||i>=26&&i<=32||i>=65)),
    ()=>all.filter((_,i)=>i!==1&&i!==2),
    ()=>[all[0],moved(svg,all[1],-20,-375,2.1),moved(svg,all[2],-281,-475,2),moved(svg,all[1],-270,-625,1.4)],
  ][n]();
  out.pflanzen.push(plant(set,n===1?{1:[124,142]}:{}));
  const R=[[90,265,335,580],[90,255,245,425],[-65,10,335,270],[-45,70,228,315],[22,526,160,645]][n];
  out.blueten.push(plant(all.filter(s=>s.b[0]>=R[0]&&s.b[1]>=R[1]&&s.b[2]<=R[2]&&s.b[3]<=R[3])));
});
document.body.innerHTML='<pre></pre>';document.querySelector('pre').textContent=JSON.stringify(out);
'''
with tempfile.TemporaryDirectory() as tmp:
    page = pathlib.Path(tmp, 'p.html')
    page.write_text('<!doctype html><meta charset=utf-8><body>' + ''.join(svgs) + '<script>' + JS + '</script>')
    dom = subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless',
        '--user-data-dir=' + tmp + '/c', '--dump-dom', page.as_uri()], capture_output=True, text=True, timeout=60).stdout
data = json.loads(html.unescape(re.search(r'<pre>(.*?)</pre>', dom, re.S)[1]))
print([len(p['t']) for p in data['pflanzen']], [len(p['t']) for p in data['blueten']], [p['b'] for p in data['pflanzen']])
pathlib.Path(sys.argv[2]).write_text('// Erzeugt von werkzeug/blumen.py aus den Zeichnungen der App.\nwindow.BLUMEN = ' + json.dumps(data, separators=(',', ':')) + ';\n')
