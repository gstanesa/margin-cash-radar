"""Freeze original SEC quarterly facts, including one opening balance per issuer."""
import csv
import json
import os
import sys
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
CIKS = {'FAST': '0000815556', 'GWW': '0000277135', 'MSM': '0001003078'}
FLOW = {'sales': 'RevenueFromContractWithCustomerExcludingAssessedTax',
        'cost_of_sales': 'CostOfGoodsAndServicesSold', 'gross_profit': 'GrossProfit'}


def rows(symbol, cik, facts):
    if int(cik) != facts['cik']:
        raise ValueError('CIK mismatch')
    tags = dict(receivables='AccountsReceivableNetCurrent', inventory='InventoryNet',
                payables='AccountsPayableTradeCurrentAndNoncurrent' if symbol == 'GWW'
                else 'AccountsPayableCurrent', **FLOW)
    filings = {}
    for field, tag in tags.items():
        for r in facts['facts']['us-gaap'][tag]['units']['USD']:
            if (r['form'] in ('10-Q', '10-K') and '2021-08-01' <= r['end'] <= '2026-09-30'
                    and r['filed'] <= '2026-12-19'):
                filings.setdefault(r['accn'], {}).setdefault(field, []).append(r)
    periods = sorted((max(v['end'] for v in fields['inventory']), accn, fields)
                     for accn, fields in filings.items() if 'inventory' in fields)
    if len(periods) != 21 or len({x[0] for x in periods}) != 21:
        raise ValueError(f'{symbol}: check filing coverage')
    prior = None
    for end, accn, fields in periods:
        meta = fields['inventory'][0]
        out = dict(symbol=symbol, quarter_end=end, filing_id=accn,
                   filed=meta['filed'], form=meta['form'], nine_month_id='')
        for field in tags:
            candidates = [v for v in fields[field] if v['end'] == end]
            if field in FLOW:
                # Longest duration is year to date, including the annual figure in a 10-K.
                start = min(v['start'] for v in candidates)
                candidates = [v for v in candidates if v['start'] == start]
                if out.setdefault('fy_start', start) != start:
                    raise ValueError((symbol, end, field))
            if len(candidates) != 1:
                raise ValueError((symbol, end, field, candidates))
            out[field] = candidates[0]['val']
        current = out.copy()
        if prior:
            out['opening_date'] = prior['quarter_end']
            same_year = prior['fy_start'] == out['fy_start']
            if same_year and out['form'] == '10-K':
                for field in FLOW:
                    out[field] -= prior[field]
            if out['form'] == '10-K':
                if not same_year or prior['form'] != '10-Q':
                    raise ValueError('Annual filing lacks nine-month reference')
                out['nine_month_id'] = prior['filing_id']
            for field in FLOW:
                if out['form'] == '10-Q':
                    direct = [v['val'] for v in fields[field] if v['end'] == end
                              and (date.fromisoformat(v['start'])-date.fromisoformat(prior['quarter_end'])).days == 1]
                    if len(direct) != 1:
                        raise ValueError((symbol,end,field,direct))
                    out[field] = direct[0]
        else:
            out['opening_date'] = ''
            for field in FLOW:
                out[field] = ''
        prior = current
        yield out


if __name__ == '__main__':
    data = []
    for symbol, cik in CIKS.items():
        if len(sys.argv) == 2:
            facts = json.loads((Path(sys.argv[1]) / (cik+'.json')).read_text())
        else:
            url = f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json'
            with urlopen(Request(url, headers={'User-Agent': os.environ['SEC_USER_AGENT']}), timeout=30) as response:
                facts = json.load(response)
        data.extend(rows(symbol, cik, facts))
    with (ROOT/'filings.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
