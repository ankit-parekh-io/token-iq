from pathlib import Path
import json,statistics
r=json.loads(Path('live.json').read_text())
out=['# TokenIQ paired benchmark','Agent payloads use cl100k_base. Elapsed times include serialization and tokenization. No inference API was called.','| Order | Full tokens | Meko tokens | Full ms | Meko ms | Full exact | Meko exact |\n|---|---|---|---|---|---|---|']
for p in r['pairs']:
    a,b=p['full'],p['selective']
    out.append(f"| {p['key']} | {a['tokens']} | {b['tokens']} | {a['ms']} | {b['ms']} | {a['correct']} | {b['correct']} |")
for k in ('full','selective'):
    rows=[p[k] for p in r['pairs']]
    out.append(f"\n{k}: {sum(x['tokens'] for x in rows)} tokens, {statistics.mean(x['tokens'] for x in rows):.1f} per task, {statistics.mean(x['ms'] for x in rows):.3f} ms mean, {sum(x['correct'] for x in rows)}/{len(rows)} correct, USD 0 model cost.")
out.append(f"\nSeparate setup: {r['index_tokens']} source tokens, {sum(e['ms'] for e in r['log'] if e['op']=='write'):.2f} ms of writes. Excludes datapack creation and transport.")
Path('benchmark.md').write_text('\n'.join(out))
