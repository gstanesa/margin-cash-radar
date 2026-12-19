"""Build a portable Altair chart, notebook and static snapshot."""
import csv
import json
from pathlib import Path
from statistics import mean

import altair as alt
import vl_convert as vl


ROOT = Path(__file__).resolve().parents[1]


def read(name):
    folder = ROOT / ("data" if name == "income" else "outputs")
    with (folder / f"{name}.csv").open() as f:
        return list(csv.DictReader(f))


base = read('forecast')[0]
cases = read('inventory_sensitivity')
errors = [r for r in read('backtest') if r['horizon'] == '1']
mae = mean(abs(float(r['average_wc_m_error'])) for r in errors)
carry = mean(abs(float(r['carry_error_m'])) for r in errors)
assert base['target'] == '2026-12-31' and len(errors) == 12
prior = float(next(r for r in read('income') if r['date']=='2025-12-31')['sales'])/1e6
current = float(base['average_wc_m'])-float(base['extra_m'])
params = []
for key, label, lo, hi in [
    ('growth_pct','Sales growth (%)',-10,35), ('margin_pct','Gross margin (%)',35,55),
    ('dso','Collection days',35,85), ('dio','Inventory days',85,175),
    ('dpo','Payables days',10,50)]:
    params.append(dict(name=key, value=float(base[key]),
                       bind=dict(input='range', name=label+'   ', min=lo, max=hi, step=.01)))
layers = []
navy, teal, muted, amber = '#112e45','#00766b','#476578','#b34623'


def label(x,y,expr,size=14,color=navy,bold=False):
    layers.append(dict(mark=dict(type='text',align='left',font='Arial',fontSize=size,
                                  fontWeight='bold' if bold else 'normal',color=color),
                       encoding=dict(x=dict(value=x),y=dict(value=y),text=dict(value=dict(expr=expr)))))


def text(x,y,s,*args):
    label(x,y,json.dumps(s),*args)


def rect(x,y,end,height,color):
    layers.append(dict(mark=dict(type='rect',color=color,cornerRadius=3),
                       encoding=dict(x=dict(value=x),x2=dict(value=end),
                                     y=dict(value=y),y2=dict(value=y+height))))


text(12,18,'FASTENAL     /     Q4 2026                                      MARGIN & CASH RADAR',13,teal,True)
text(12,55,'How much funding would growth require?',30,navy,True)
text(12,86,'Compared with Q3 average trade working capital of $2,919.40M   •   USD millions',15,muted)
rect(10,107,390,101,'#eef2f6')
rect(402,107,790,101,'#eef2f6')
label(26,132,"datum.delta >= 0 ? 'MORE FUNDING NEEDED' : 'LESS FUNDING NEEDED'",13,dict(expr=f"datum.delta >= 0 ? '{amber}' : '{teal}'"),True)
label(26,174,"'$' + format(abs(datum.delta), ',.2f') + 'M'",34,navy,True)
text(420,132,'ONE-QUARTER MEAN ABSOLUTE ERROR',13,muted,True)
text(420,170,f'${mae:.2f}M',29,navy,True)
text(594,171,f'{len(errors)} historical cases',14,muted)
for i,(title,key) in enumerate([('Projected sales','sales'),('Gross profit','profit'),('Average investment','wc'),('Break-even inventory','threshold')]):
    x=12+i*198
    text(x,239,title,14,muted)
    label(x,268,"format(datum.threshold,'.2f') + ' days'" if i==3 else f"'$' + format(datum.{key},',.2f') + 'M'",21,navy,True)
text(12,312,'Inventory sensitivity',20,navy,True)
text(12,338,'Each row uses your sales, margin, collection and payment assumptions. Only inventory days vary.',14,muted)
for i,(name,d) in enumerate([('Your settings','dio'),('Repeat prior Q4',cases[0]['dio']),('Repeat seasonal rise',cases[1]['dio']),('Hold Q3 level',cases[2]['dio'])]):
    y=377+i*36
    text(12,y,name,14,navy,i==0)
    label(177,y,"format("+d+",'.2f') + ' d'",14,muted)
    val=f"(datum.delta + ({d}-dio)*datum.cost/92)"
    end=f"450+165*{val}/datum.span"
    rect(dict(expr=f'min(450,{end})'),y-7,dict(expr=f'max(450,{end})'),14,dict(expr=f"{val} >= 0 ? '{amber}' : '{teal}'"))
    label(640,y,"format("+val+",'+,.2f') + 'M'",16,navy,True)
rect(449,356,451,148,navy)
text(284,520,'Less funding',12,muted)
text(501,520,'More funding',12,muted)
label(12,558,"'Growth ' + format(growth_pct,'.2f') + '%     /     Margin ' + format(margin_pct,'.2f') + '%     /     DSO ' + format(dso,'.2f') + '     /     DIO ' + format(dio,'.2f') + '     /     DPO ' + format(dpo,'.2f')",15,teal,True)
text(12,594,f'Repeating the prior quarter’s average had a ${carry:.2f}M historical error. The base model was less accurate.',14,navy)
text(12,618,'Break-even holds other drivers fixed. Service impact is unknown. Funding differences are estimates.',14,muted)
text(12,645,'Source  •  Fastenal quarterly filings through Q3 2026   /   Local dbt model   /   October 20 cutoff',12,muted)
spec=dict(width=800,height=665,background='white',padding=16,params=params,
          data=dict(values=[dict(anchor=current)]),layer=layers,config=dict(view=dict(stroke=None)),
          transform=[{'calculate':v,'as':k} for k,v in [
              ('sales',f'{prior}*(1+growth_pct/100)'),('profit','datum.sales*margin_pct/100'),
              ('cost','datum.sales-datum.profit'),('wc','(datum.sales*dso+datum.cost*(dio-dpo))/92'),
              ('delta','datum.wc-datum.anchor'),('threshold','dpo+(datum.anchor*92-datum.sales*dso)/datum.cost'),
              ('span','max(1,abs(datum.delta),abs(datum.delta+(85-dio)*datum.cost/92),abs(datum.delta+(175-dio)*datum.cost/92))')]])
chart=alt.LayerChart.from_dict(spec)
out = ROOT / 'outputs'
out.joinpath('scenario.png').write_bytes(vl.vegalite_to_png(spec, scale=1.5))
style = """<style>
body{background:#eef2f6;margin:24px auto;max-width:1180px;font:15px Arial;color:#112e45}
#vega-chart.vega-embed{display:flex;flex-wrap:wrap;align-items:center;background:white}
.vega-bindings{padding:22px;min-width:225px}
.vega-bindings:before{content:'Adjust assumptions';font:bold 20px Arial}
.vega-bind{margin:24px 0;font-weight:bold}
.vega-bind-name{display:block;margin-bottom:8px}
.vega-bind input{width:178px;accent-color:#00766b;vertical-align:middle}
.vega-bind label{display:block}
.vega-bindings:after{content:'Reload to restore the base case.';font-size:13px;color:#476578}
</style>"""
html = vl.vegalite_to_html(spec,bundle=True).replace('<title>Chart</title>',
    '<title>Fastenal | Q4 funding scenarios</title>'+style)
out.joinpath('scenario.html').write_text(html)
code='import altair as alt, json\nscenario = alt.LayerChart.from_dict(json.loads('+repr(json.dumps(spec))+'))\nscenario'
cell=dict(cell_type='code',execution_count=None,metadata={},outputs=[],source=code.splitlines(True))
out.joinpath('Fastenal.ipynb').write_text(json.dumps(dict(cells=[cell],metadata=dict(
    kernelspec=dict(display_name='Python 3',language='python',name='python3')),nbformat=4,nbformat_minor=4)))
for d,expected in [(base['dio'],'146.84'),('124.46','89.82'),('130.91','0.02')]:
    params[3]['value']=float(d)
    svg=vl.vegalite_to_svg(spec)
    assert '$'+expected+'M' in svg, d
