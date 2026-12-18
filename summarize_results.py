"""Recompute paper summaries from the archived result CSVs; Python 3.9+, stdlib only."""
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev
import csv
import json

ROOT = Path(__file__).resolve().parent
METHODS = ('min_norm', 'rms_energy', 'ties', 'pcb_github', 'neuromerging')
FIELDS = {'ACC': 'merged_accuracy', 'MAA': 'MAA', 'FGT': 'FGT', 'BWT': 'BWT'}


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def aggregate(items, method):
    """Equal task weights within a run, order means within seed, then seed statistics."""
    values = defaultdict(list)
    orders = defaultdict(lambda: defaultdict(list))
    for run in items:
        rows = [row for row in run['rows'] if row['method'] == method]
        tasks = [row for row in rows if row['task'] != 'Average']
        summary = next(row for row in rows if row['task'] == 'Average')
        accuracy_field = 'final_accuracy' if method == 'orbit_sequential' else 'merged_accuracy'
        acc = mean(float(row[accuracy_field]) for row in tasks)
        assert abs(acc - float(summary[accuracy_field])) < 1e-10, run['run_id']
        fields = dict(FIELDS, ACC=accuracy_field)
        if run['category'] == 'nlp_merging':
            fields = {'ACC': accuracy_field, 'Ret': 'retention'}
        for metric, field in fields.items():
            value = float(summary[field]) * 100
            values[(metric, run['seed'])].append(value)
            orders[run['order']][metric].append(value)
    metrics = {}
    for metric in sorted({metric for metric, _ in values}):
        seeds = {str(seed): mean(v) for (name, seed), v in values.items() if name == metric}
        metrics[metric] = {'mean': mean(seeds.values()),
                           'sample_sd': stdev(seeds.values()), 'seed_means': seeds}
    return {'n_runs': len(items), 'metrics': metrics,
            'orders': {order: {key: mean(v) for key, v in fields.items()}
                       for order, fields in sorted(orders.items())}}


def summarize():
    manifest = json.loads((ROOT / 'run_manifest.json').read_text(encoding='utf-8'))
    runs = [dict(run, rows=read_csv(ROOT / run['results_file'])) for run in manifest['runs']]

    def select(category, projection=None, rank=None, benchmark=None):
        selected = [run for run in runs if run['category'] == category
                    and (projection is None or run['projection'] == projection)
                    and (rank is None or run['rank'] == rank)
                    and (benchmark is None or run['benchmark'] == benchmark)]
        assert len(selected) == (3 if category == 'nlp_merging' else 9)
        keys = {(run['order'], run['seed']) for run in selected}
        assert len(keys) == len(selected)
        return selected

    standard = select('projection', 'q_k')
    long = select('long_sequence')
    sequential = {name: select('sequential', benchmark=name)
                  for name in ('standard_cl', 'large_tasks')}
    merging = select('nlp_merging')
    report = {
        'units': 'percent; differences are absolute differences of percentage accuracies',
        'run_count': len(runs),
        'projection_ablation': {p: aggregate(select('projection', p), 'min_norm')
                               for p in ('q', 'k', 'v', 'q_k', 'q_v', 'q_k_v')},
        'rank_ablation': {str(r): aggregate(select('rank', rank=r), 'min_norm')
                          for r in (1, 2, 4, 8, 16, 32)},
        'cl_merging': {name: {m: aggregate(items, m) for m in METHODS}
                       for name, items in (('standard_cl', standard), ('large_tasks', long))},
        'sequential': {name: aggregate(items, 'orbit_sequential')
                       for name, items in sequential.items()},
        'nlp_merging': {m: aggregate(merging, m) for m in METHODS},
        'nlp_per_task': {},
        'training_comparison': {},
    }
    for method in ('independent',) + METHODS:
        per_task = defaultdict(list)
        for run in merging:
            for row in run['rows']:
                if row['task'] == 'Average' or row['method'] != (
                        'min_norm' if method == 'independent' else method):
                    continue
                field = 'independent_accuracy' if method == 'independent' else 'merged_accuracy'
                per_task[row['task']].append(float(row[field]) * 100)
        report['nlp_per_task'][method] = {task: mean(v) for task, v in sorted(per_task.items())}
    for benchmark, method in (('standard_cl', 'min_norm'), ('large_tasks', 'ties')):
        ind = report['cl_merging'][benchmark][method]['metrics']['ACC']
        seq = report['sequential'][benchmark]['metrics']['ACC']
        report['training_comparison'][benchmark] = {
            'independent': ind, 'sequential': seq, 'difference': seq['mean'] - ind['mean']}
    (ROOT / 'summary.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    result = summarize()
    print(f"Summarized {result['run_count']} runs.")
    for name, row in result['training_comparison'].items():
        print(f"{name}: independent {row['independent']['mean']:.2f}%, "
              f"sequential {row['sequential']['mean']:.2f}%")
    print(f"NLP min_norm: {result['nlp_merging']['min_norm']['metrics']['ACC']['mean']:.2f}%")
