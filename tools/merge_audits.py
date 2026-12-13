"""Combine non-overlapping link-audit checkpoints for the exact same catalog.
No network calls, catalog changes or inference of functional availability.
"""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from check_links import ROOT, load, select_rows, write_report

RESULTS = {'http_response', 'http_error', 'blocked_or_limited', 'inconclusive',
           'skipped_sensitive', 'skipped_sensitive_redirect'}


def merge_reports(catalog, digest, scope, reports):
    if scope not in ('priority', 'review', 'all') or not reports:
        raise ValueError('Scope o report mancanti')
    selected = select_rows(catalog, scope)
    total = len(selected)
    positions = {}
    for report in reports:
        if (report.get('catalog_sha256') != digest or report.get('scope') != scope
                or report.get('selected') != total):
            raise ValueError('Catalogo/scope/numero selezionato non corrispondente')
        start, planned = report.get('offset'), report.get('planned')
        items = report.get('items')
        if (type(start) is not int or type(planned) is not int or not isinstance(items, list)
                or start < 0 or planned < 0 or start + planned > total or len(items) > planned):
            raise ValueError('Intervallo del report non valido')
        end = start + len(items)
        if report.get('next_offset') != (end if end < total else None):
            raise ValueError('next_offset incoerente')
        if report.get('complete') is True and len(items) != planned:
            raise ValueError('Blocco dichiarato completo ma incompleto')
        for pos, item in enumerate(items, start):
            expected = selected[pos]
            if (not isinstance(item, dict) or item.get('id') != expected['id']
                    or item.get('url') != expected['url'] or item.get('result') not in RESULTS):
                raise ValueError('Record/URL/esito inatteso alla posizione '+str(pos))
            if pos in positions:
                raise ValueError('Report sovrapposti alla posizione '+str(pos))
            positions[pos] = item
    missing = [i for i in range(total) if i not in positions]
    ranges = []
    for i in missing:
        if ranges and ranges[-1]['offset'] + ranges[-1]['limit'] == i:
            ranges[-1]['limit'] += 1
        else:
            ranges.append({'offset': i, 'limit': 1})
    ordered = [positions[i] for i in sorted(positions)]
    return {'catalog_sha256': digest, 'scope': scope, 'selected': total,
            'covered': len(positions), 'coverage_complete': not missing,
            'missing_ranges': ranges, 'result_counts': dict(sorted(Counter(i['result'] for i in ordered).items())),
            'method': 'Coverage of processed records, including skips and inconclusive results; not a functional availability test.',
            'items': ordered}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scope', choices=['priority','review','all'], default='all')
    parser.add_argument('--output', type=Path, default=Path('reports/merged-audit.json'))
    parser.add_argument('reports', type=Path, nargs='+')
    args = parser.parse_args()
    if args.output.resolve() in {p.resolve() for p in args.reports}:
        parser.error('Non sovrascrivere un report sorgente')
    try:
        digest = hashlib.sha256((ROOT/'bookmarks.json').read_bytes()).hexdigest()
        report = merge_reports(load()['items'], digest, args.scope,
                               [json.loads(p.read_text(encoding='utf-8')) for p in args.reports])
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
    write_report(args.output, report)
    print(f"Copertura: {report['covered']}/{report['selected']} (esclusioni comprese)")
    print('Intervalli mancanti:', json.dumps(report['missing_ranges']))
    return 0 if report['coverage_complete'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
