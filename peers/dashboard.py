"""Render a portable comparison from tested rows. No network requests."""
import csv
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
with (folder / 'metrics.csv').open() as stream:
    rows = list(csv.DictReader(stream))
template = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Distributor comparison | Margin &amp; Cash Radar</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#18344b;background:#f2f5f6;font:16px/1.5 system-ui}
main{max-width:1080px;margin:auto;padding:4vw 3vw}header,b{color:#006c60}header{font-weight:700;letter-spacing:2px;font-size:13px}
h1{font-size:clamp(29px,4.2vw,48px);letter-spacing:-.035em;line-height:1.1;margin:16px 0}
section{background:white;border:1px solid #dbe3e6;padding:22px;margin:24px 0;border-radius:12px;overflow:auto}
button{font:inherit;padding:7px 13px;border:1px solid #bed0d7;color:inherit;background:white;border-radius:6px;margin:3px}
button[aria-pressed=true]{background:#15374e;color:white}button:hover{cursor:pointer;border-color:#007367}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;white-space:nowrap}
td,th{text-align:right;padding:12px 9px;border-bottom:1px solid #e4ebee}td:first-child,th:first-child{text-align:left}
th{font-size:14px}svg{width:100%;min-width:680px;display:block}h2{margin:0 0 12px;font-size:21px}
footer,small{color:#475e6d;font-size:14px}p{max-width:880px}a{color:#006c60}
</style><main><header>MARGIN &amp; CASH RADAR &nbsp; / &nbsp; DISTRIBUTION</header>
<h1>Inventory days fell at all three distributors</h1>
<p>Fastenal cut about 17 days year over year, the biggest decline in this group. Its inventory still represented nearly 119 days of cost of sales, compared with 68 at Grainger and 98 at MSC.</p>
<section><div id="buttons"></div><div id="plot" aria-live="polite"></div>
<small>Each point uses the actual fiscal quarter end. Hover for values. MSC closes earlier than its peers.</small></section>
<section><h2>Latest reported quarters · 2026</h2><table><thead><tr><th>Company</th><th>Period end</th><th>Margin</th><th>Collection</th><th>Inventory</th><th>Payables</th><th>Cash cycle</th><th>Cycle YoY</th></tr></thead><tbody id="latest"></tbody></table>
<p>All timing measures are in days. MSC sells some receivables, so a lower reported collection period alone cannot establish faster customer payment. Product mix, costs and supplier terms also differ.</p></section>
<footer>SEC Forms 10-Q and 10-K · Filings through December 19, 2026 · 20 quarters per company · Opening and closing balances averaged. Total sales approximate credit sales and cost of sales approximates purchases. Historical comparison only.</footer></main>
<script>
const data=ROWS, names={FAST:'Fastenal',GWW:'Grainger',MSM:'MSC Industrial'},colors=['#007469','#ae481d','#51479c'];
const metrics={dio:'Inventory days',ccc:'Cash cycle',dso:'Collection days',dpo:'Payables days',gross_margin_pct:'Gross margin %'};
const groups=Object.keys(names).map(s=>data.filter(r=>r.symbol===s));
const num=v=>Number(v).toFixed(2);
groups.forEach(g=>{let r=g.at(-1);document.querySelector('#latest').insertAdjacentHTML('beforeend','<tr>'+[names[r.symbol],r.quarter_end,num(r.gross_margin_pct)+'%',num(r.dso),num(r.dio),num(r.dpo),num(r.ccc),num(r.ccc-g.at(-5).ccc)].map(v=>'<td>'+v+'</td>').join('')+'</tr>')});
function draw(k){
document.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.value===k));
const values=data.map(r=>+r[k]),step=k==='gross_margin_pct'?2:Math.ceil((Math.max(...values)-Math.min(...values))/25)*5;
const min=Math.floor(Math.min(...values)/step)*step,max=Math.ceil(Math.max(...values)/step)*step;
let x=t=>55+710*(Date.parse(t)-Date.UTC(2021,9,1))/(Date.UTC(2026,8,30)-Date.UTC(2021,9,1)),y=v=>275-240*(v-min)/(max-min);
let html='<svg viewBox="0 0 960 324" role="img" aria-label="'+metrics[k]+' by quarter" fill="#496271" font-size="14">';
for(let v=min;v<=max;v+=step)html+='<path stroke="#dfe7ec" d="M55 '+y(v)+'h710"/><text x="8" y="'+(y(v)+5)+'">'+v+'</text>';
for(let i=2022;i<=2026;i++)html+='<text x="'+x(i+'-01-01')+'" y="310">'+i+'</text>';
let bottom=0;
groups.map((g,i)=>({g,c:colors[i]})).sort((a,b)=>b.g.at(-1)[k]-a.g.at(-1)[k]).forEach(({g,c})=>{
let last=g.at(-1),base=y(last[k]),label=Math.max(base,bottom+23);bottom=label;
html+='<polyline fill="none" stroke="'+c+'" stroke-width="3" points="'+g.map(r=>x(r.quarter_end)+','+y(r[k])).join(' ')+'"/>';
for(let r of g)html+='<circle fill="'+c+'" cx="'+x(r.quarter_end)+'" cy="'+y(r[k])+'" r="4"><title>'+names[r.symbol]+' · '+r.quarter_end+' · '+num(r[k])+'</title></circle>';
html+='<path stroke="'+c+'" d="M'+x(last.quarter_end)+' '+base+'L782 '+label+'"/><text fill="'+c+'" font-weight="600" x="789" y="'+(label+5)+'">'+names[last.symbol]+' '+num(last[k])+'</text>'});
document.querySelector('#plot').innerHTML=html+'</svg>'}
for(let [k,n] of Object.entries(metrics)){let b=document.createElement('button');b.value=k;b.textContent=n;b.onclick=()=>draw(k);document.querySelector('#buttons').append(b)}draw('dio')
</script></html>"""
(folder / 'comparison.html').write_text(template.replace('ROWS', json.dumps(rows).replace('<',r'\u003c')))
