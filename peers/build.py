"""Run the opt-in DuckDB build in isolation and export Tableau-ready rows."""
import os
import runpy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import duckdb

root = Path(__file__).resolve().parents[1]
os.chdir(root / 'dbt')
with TemporaryDirectory() as tmp:
    db = Path(tmp) / 'peer.duckdb'
    profile = Path('profiles.example.yml').read_text().replace(':memory:', str(db))
    (Path(tmp) / 'profiles.yml').write_text(profile)
    subprocess.run([str(Path(sys.executable).with_name('dbt')), 'build',
                    '--target', 'local', '--profiles-dir', tmp, '--vars', '{"peers": true}'],
                   check=True, env={**os.environ, 'DBT_SEND_ANONYMOUS_USAGE_STATS': 'false'})
    with duckdb.connect(str(db), read_only=True) as conn:
        conn.execute("""copy (select symbol,quarter_end,filed,filing_id,quarter_days,
            sales,cost_of_sales,gross_profit,gross_margin_pct,dso,dio,dpo,ccc,average_wc
            from peer_metrics order by symbol,quarter_end)
            to '../peers/metrics.csv' (header, delimiter ',')""")
    runpy.run_path(str(root / 'peers' / 'dashboard.py'))
