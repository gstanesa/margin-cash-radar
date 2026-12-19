"""Build a draft only. Use Tableau Save As and verify clean reopen before replacing the release."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET
import zipfile
from tableauhyperapi import HyperProcess, Telemetry, Connection, CreateMode, Inserter, TableName

folder = Path(__file__).resolve().parent
with (folder / 'metrics.csv').open() as file:
    records = list(csv.DictReader(file))
names = {'FAST': 'Fastenal', 'GWW': 'Grainger', 'MSM': 'MSC Industrial'}
latest = {}
for ticker in names:
    rows = sorted((r for r in records if r['symbol']==ticker),key=lambda r:r['quarter_end'])
    assert len(rows)==20 and rows[-1]['quarter_end']==('2026-08-29' if ticker=='MSM' else '2026-09-30')
    latest[ticker] = rows[-1]
fast = latest['FAST']
daily = int(fast['cost_of_sales']) / int(fast['quarter_days']) / 1e6
headers = ['Company','InventoryDays','Cycle','MarginPct','FastDaily','FastInventory','FastCycle','FastWC']
values = [[names[t],float(r['dio']),float(r['ccc']),float(r['gross_margin_pct']),daily,
           float(fast['dio']),float(fast['ccc']),float(fast['average_wc'])/1e6] for t,r in latest.items()]
formulas = {'InventoryPeriod':'[InventoryDays]', 'CashPeriod':'[Cycle]', 'Margin':'[MarginPct]',
            'DailyCost':'[FastDaily]', 'NewDays':'[FastInventory]-[Parameters].[Reduction]',
            'NewCycle':'[FastCycle]-[Parameters].[Reduction]',
            'Decrease':'[FastDaily]*[Parameters].[Reduction]',
            'NewWC':'[FastWC]-[Decrease]'}
E=ET.SubElement
W=ET.Element('workbook',{'version':'18.1','original-version':'18.1','source-platform':'mac','source-build':'2018.1.0 (20181.18.0416.1135)'})
E(W,'preferences')
sources=E(W,'datasources')
P=E(sources,'datasource',name='Parameters',inline='true',version='18.1')
col=E(P,'column',{'param-domain-type':'range'},caption='Inventory days removed',name='[Reduction]',
      datatype='integer',role='measure',type='quantitative',value='5')
E(col,'calculation',{'class':'tableau'},formula='5')
E(col,'range',min='0',max='15',granularity='1')
D=E(sources,'datasource',name='federated.radar',caption='Distributor benchmarks',inline='true',version='18.1')
con=E(D,'connection',{'class':'federated'})
nc=E(E(con,'named-connections'),'named-connection',name='textscan.csv',caption='Peers')
E(nc,'connection',{'class':'textscan','directory':'Data','filename':'Peers.csv','server':'','header':'yes'})
rel=E(con,'relation',connection='textscan.csv',name='Peers',type='table',table='[Peers#csv]')
columns=E(rel,'columns',{'header':'yes','separator':',','locale':'en_US'})
for i,k in enumerate(headers):
    typ='real' if i else 'string'
    E(columns,'column',datatype=typ,name=k,ordinal=str(i))
    E(D,'column',datatype=typ,name=f'[{k}]',role='measure' if i else 'dimension',type='quantitative' if i else 'nominal')
for k,formula in formulas.items():
    col=E(D,'column',name=f'[{k}]',datatype='real',role='measure',type='quantitative',
          **{'default-format':'n#,##0.00'})
    E(col,'calculation',{'class':'tableau'},formula=formula)
ex=E(D,'extract',enabled='true',units='records',count='-1')
ec=E(ex,'connection',{'class':'hyper','dbname':'Data/Peers.hyper','schema':'Extract','access_mode':'readonly','authentication':'auth-none','default-settings':'yes'})
E(ec,'relation',name='Extract',type='table',table='[Extract].[Extract]')
sheets=E(W,'worksheets')
charts=[('Inventory days','InventoryPeriod'),('Cash cycle (days)','CashPeriod'),('Gross margin (%)','Margin')]
cards=[('Cost per day ($M)','DailyCost'),('Inventory days after','NewDays'),('Cash cycle after','NewCycle'),('Avg. capital ($M)','NewWC'),('Less funding ($M)','Decrease')]
for name,k in charts+cards:
    bar=(name,k) in charts
    sheet=E(sheets,'worksheet',name=name)
    table=E(sheet,'table')
    view=E(table,'view')
    ds=E(view,'datasources')
    for src in [D,P]:
        E(ds,'datasource',name=src.get('name'),caption=src.get('caption',src.get('name')))
    for src in [P,D]:
        dep=E(view,'datasource-dependencies',datasource=src.get('name'))
        dep.extend(src.findall('column'))
    inst=f'[avg:{k}:qk]'
    E(dep,'column-instance',column=f'[{k}]',derivation='Avg',name=inst,pivot='key',type='quantitative')
    if bar:
        E(dep,'column-instance',column='[Company]',derivation='None',name='[none:Company:nk]',pivot='key',type='nominal')
    E(view,'aggregation',value='true')
    E(table,'style')
    pane=E(E(table,'panes'),'pane')
    E(E(pane,'view'),'breakdown',value='auto')
    E(pane,'mark',{'class':'Bar' if bar else 'Text'})
    E(E(pane,'encodings'),'text',column='[federated.radar].'+inst)
    style=E(pane,'style')
    rule=E(style,'style-rule',element='mark')
    E(rule,'format',attr='color',value='#00796f' if k in ('Decrease','Margin') else '#244967')
    E(rule,'format',attr='mark-labels-show',value='true')
    E(rule,'format',attr='size',value='1.5' if not bar else '0.7')
    E(table,'rows').text='[federated.radar].[none:Company:nk]' if bar else ''
    E(table,'cols').text='[federated.radar].'+inst if bar else ''
title='Working capital | Distributor comparison'
dash=E(E(W,'dashboards'),'dashboard',name=title)
E(dash,'style')
E(dash,'size',{'maxheight':'760','minheight':'760','maxwidth':'1190','minwidth':'1190'})
dss=E(dash,'datasources')
for src in [D,P]: E(dss,'datasource',name=src.get('name'))
dep=E(dash,'datasource-dependencies',datasource='Parameters')
dep.extend(P.findall('column'))
zones=E(dash,'zones')
def zone(x,y,w,h,**kw):
    return E(zones,'zone',id=str(len(zones)+1),x=str(x),y=str(y),w=str(w),h=str(h),**kw)
def note(x,y,w,h,msg,size=12,color='#163750'):
    z=zone(x,y,w,h,**{'type-v2':'text'})
    E(E(z,'formatted-text'),'run',fontsize=str(size),fontcolor=color,bold='true').text=msg
note(1900,1200,96500,4200,'DISTRIBUTOR BENCHMARKS     /     2026                                       SEC FILINGS     •     USD MILLIONS',10,'#00796f')
note(1900,5800,96000,6300,'Fastenal has the highest gross margin and the longest cash cycle',18)
note(1900,12700,96000,4700,'Quarter ends     Fastenal and Grainger   Sep 30     /     MSC Industrial   Aug 29      •      Each chart has its own scale.',11)
for i,(name,k) in enumerate(charts):
    zone(1600+32500*i,18400,31600,31500,name=name)
note(1900,51600,96500,4400,'FASTENAL    /    INVENTORY STRESS TEST                                          Q3 2026    •    92 DAYS',11,'#00796f')
note(1900,56800,64000,5800,'How much less funding would Fastenal need?',17)
note(1900,63300,65100,5000,'Starting point    118.90 inventory days    /    $2,919.40M average trade working capital',10)
zone(68400,55500,29400,11400,**{'type-v2':'paramctrl','param':'[Parameters].[Reduction]','mode':'slider'})
for i,(name,k) in enumerate(cards):
    zone(1600+i*19500,69500,18700,13900,name=name)
note(1900,84800,96200,6600,'Hold sales, costs, collections and payment timing fixed. Lower average funding is hypothetical.\nBefore cutting stock, check fill rates, stockouts and supplier lead times. Service impact is unknown.',11)
note(1900,93300,96200,5200,'MSC sells some receivables, which can shorten its reported cash cycle. Product mix and costs also differ.',10,'#476578')
windows=E(W,'windows',{'saved-dpi-scale-factor':'1.0','source-height':'760'})
window=E(windows,'window',{'class':'dashboard','name':title,'maximized':'true'})
views=E(window,'viewpoints')
for name,k in charts+cards:
    E(E(views,'viewpoint',name=name),'zoom',type='entire-view')
E(window,'active',id='4')
E(window,'device-preview')
ET.indent(W)
with TemporaryDirectory() as tmp:
    data=Path(tmp)/'Peers.csv'
    with data.open('w',newline='') as file:
        csv.writer(file).writerows([headers]+values)
    extract=Path(tmp)/'Peers.hyper'
    with HyperProcess(Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU,parameters={'log_config':''}) as proc:
        with Connection(proc.endpoint,str(extract),CreateMode.CREATE_AND_REPLACE) as db:
            db.execute_command('CREATE SCHEMA "Extract"')
            fields=', '.join('"'+key+'" '+('DOUBLE PRECISION' if i else 'TEXT') for i,key in enumerate(headers))
            db.execute_command('CREATE TABLE "Extract"."Extract" ('+fields+')')
            with Inserter(db,TableName('Extract','Extract')) as ins:
                ins.add_rows(values)
                ins.execute()
            assert db.execute_scalar_query('SELECT COUNT(*) FROM "Extract"."Extract"')==3
    with zipfile.ZipFile(folder/'Distributor Draft.twbx','w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('Distributor Comparison.twb',ET.tostring(W,encoding='utf-8',xml_declaration=True))
        z.write(extract,'Data/Peers.hyper')
        z.write(data,'Data/Peers.csv')
