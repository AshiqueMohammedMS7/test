import json, argparse, csv
from pathlib import Path
from eval.metrics import keyword_f1, numeric_score, units_present, smiles_validity, reasoning_score, overall_score

def load_jsonl(p: Path):
    with p.open('r', encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if line:
                yield json.loads(line)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prompts', type=Path, required=True)
    ap.add_argument('--outputs', type=Path, required=True)
    ap.add_argument('--report', type=Path, required=True)
    ap.add_argument('--summary', type=Path, required=False, default=None)
    args = ap.parse_args()

    prompts = {o['id']: o for o in load_jsonl(args.prompts)}
    outputs = {o['id']: o for o in load_jsonl(args.outputs)}

    args.report.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for pid, pobj in prompts.items():
        exp = pobj.get('expected', {})
        out_text = outputs.get(pid, {}).get('text', '')

        k = keyword_f1(out_text, exp.get('keywords', []))
        n = numeric_score(out_text, exp.get('numbers', []))
        u = units_present(out_text, exp.get('units_required', []))
        s = smiles_validity(out_text, exp.get('smiles', []))
        r = reasoning_score(out_text)
        overall = overall_score(k, n*u, s, r)

        rows.append({
            'id': pid,
            'domain': pobj.get('domain',''),
            'keyword_f1': round(k,3),
            'numeric': round(n,3),
            'units_ok': round(u,3),
            'smiles_valid': round(s,3),
            'reasoning': round(r,3),
            'overall': round(overall,1),
        })

    with args.report.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    if args.summary:
        avg_overall = sum(r['overall'] for r in rows)/len(rows)
        by_domain = {}
        for r in rows:
            by_domain.setdefault(r['domain'], []).append(r['overall'])
        with args.summary.open('w', encoding='utf-8') as f:
            f.write('# Evaluation Summary\n\n')
            f.write(f'Items: {len(rows)}\n\n')
            f.write(f'Average Overall: {avg_overall:.1f}\n\n')
            f.write('## Domain Averages\n')
            for d, vals in by_domain.items():
                f.write(f'- {d}: {sum(vals)/len(vals):.1f}\n')

    print(f'Wrote CSV report to {args.report}')
    if args.summary:
        print(f'Wrote Markdown summary to {args.summary}')

if __name__ == '__main__':
    main()
