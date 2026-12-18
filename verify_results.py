"""Verify archived CSV integrity and ORBIT values in the eight result tables."""
from collections import defaultdict
from hashlib import sha256
from statistics import mean
import json
import re
from summarize_results import ROOT, summarize

report = summarize()
manifest = json.loads((ROOT/'run_manifest.json').read_text(encoding='utf-8'))
for run in manifest['runs']:
    for kind in ('results', 'stages'):
        if f'{kind}_file' in run:
            assert sha256((ROOT/run[f'{kind}_file']).read_bytes()).hexdigest() == run[f'{kind}_sha256']
tables = json.loads((ROOT/'paper_tables.json').read_text(encoding='utf-8'))['tables']
checks = defaultdict(list)


def check(table, row, values):
    published = next(entry for entry in tables[table] if entry['row'] == row)
    expected = [number for cell in published['numbers'] for number in cell]
    assert len(expected) == len(values), (table, row, expected, values)
    for stated, recomputed in zip(expected, values):
        difference = abs(stated - recomputed)
        assert difference <= 0.00500001, (table, row, stated, recomputed)
        checks[table].append(difference)


def metrics(result):
    return [result['metrics'][name]['mean'] for name in ('ACC', 'MAA', 'FGT', 'BWT')]


main = {b: report['cl_merging'][b][m] for b, m in [('standard_cl','min_norm'),('large_tasks','ties')]}
for training in ('independent', 'sequential'):
    selected = main if training == 'independent' else report['sequential']
    values = []
    for benchmark in ('standard_cl', 'large_tasks'):
        result = selected[benchmark]
        values.extend(row['ACC'] for _, row in sorted(result['orders'].items()))
        values.append(result['metrics']['ACC']['mean'])
    check('tab:main', f'ORBIT ({training})', values)
for row in tables['tab:stages']:
    benchmark = 'large_tasks' if ' LT ' in row['row'] else 'standard_cl'
    selected = main if row['row'].startswith('Independent') else report['sequential']
    order = 'order_' + re.search(r'Order-(\d)', row['row']).group(1)
    check('tab:stages', row['row'], [selected[benchmark]['orders'][order][m] for m in ('ACC','MAA','FGT','BWT')])
names = {'Independent':'independent', 'min_norm':'min_norm', 'rms_energy':'rms_energy',
         'TIES-Merging':'ties', 'PCB-Merging':'pcb_github', 'NeuroMerging':'neuromerging'}
tasks = ('paws','qasc','quartz','story_cloze','wiki_qa','winogrande','wsc')
for name, method in names.items():
    task_values = [report['nlp_per_task'][method][task] for task in tasks]
    check('tab:merge_tasks', name, task_values + [mean(task_values)])
    if method != 'independent':
        result = report['nlp_merging'][method]['metrics']
        check('tab:merge_summary', name, [result['ACC']['mean'],result['Ret']['mean']])
        row_name = next(row['row'] for row in tables['tab:cl_merging'] if row['row'].startswith(name))
        check('tab:cl_merging', row_name, [report['cl_merging'][b][method]['metrics']['ACC']['mean']
                                        for b in ('standard_cl','large_tasks')])
for name, projection in [('Q','q'),('K','k'),('V','v'),('QK','q_k'),('QV','q_v'),('QKV','q_k_v')]:
    check('tab:projections', name, metrics(report['projection_ablation'][projection]))
for rank, result in report['rank_ablation'].items():
    check('tab:rank', rank, metrics(result))
for name, benchmark in [('Standard CL Benchmark','standard_cl'),('Large Number of Tasks','large_tasks')]:
    result = report['training_comparison'][benchmark]
    values = [result[t][field] for t in ('sequential','independent') for field in ('mean','sample_sd')]
    check('tab:training', name, values + [result['difference']])
verification = {'status':'passed', 'run_count':len(manifest['runs']),
    'raw_csv_count':sum('results_file' in r for r in manifest['runs']) + sum('stages_file' in r for r in manifest['runs']),
    'tables_with_orbit_values_checked':len(checks), 'numeric_cells_checked':sum(map(len,checks.values())),
    'rounding_tolerance_percent':0.00500001,
    'per_table':{key:{'cells':len(v),'maximum_absolute_difference_percent':max(v)} for key,v in checks.items()},
    'scope':'ORBIT result cells only. External baselines are attributed manuscript transcriptions; they are not recomputed from ORBIT data.'}
(ROOT/'verification.json').write_text(json.dumps(verification, indent=2)+'\n', encoding='utf-8')
print(f"Verified {verification['raw_csv_count']} CSV hashes and {verification['numeric_cells_checked']} ORBIT result cells.")
