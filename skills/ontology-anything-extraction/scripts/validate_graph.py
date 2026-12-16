#!/usr/bin/env python3
"""Validate ontology-extraction/1 JSON from a file or stdin, without writes."""
import json
import sys


def require(condition, location):
    if not condition:
        raise ValueError(location)


def object_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate JSON key: ' + repr(key))
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError('non-JSON constant: ' + value)


def fields(value, keys, location):
    require(isinstance(value, dict) and value.keys() == set(keys.split()), location + ': unexpected or missing fields')


def text(value, location):
    require(isinstance(value, str) and bool(value.strip()), location + ': expected nonblank string')


def rows(value, location):
    require(isinstance(value, list), location + ': expected array')
    return enumerate(value)


def validate(graph):
    fields(graph, 'contract validation coverage entities relations held', '$')
    require(graph['contract'] == 'ontology-extraction/1', 'contract: unsupported version')
    require(graph['validation'] in ('local_structural', 'manual_only'), 'validation: invalid value')
    cov = graph['coverage']
    fields(cov, 'status units', 'coverage')
    units = {}
    for i, unit in rows(cov['units'], 'coverage.units'):
        loc = f'coverage.units[{i}]'
        fields(unit, 'source_id locator status reason', loc)
        for key in ('source_id', 'locator'):
            text(unit[key], loc + '.' + key)
        pair = unit['source_id'], unit['locator']
        require(pair not in units, loc + ': duplicate unit')
        status = unit['status']
        require(status in ('reviewed', 'missing', 'skipped', 'failed', 'unreviewed'), loc + ': invalid status')
        if status == 'reviewed':
            require(unit['reason'] is None, loc + ': reviewed reason must be null')
        else:
            text(unit['reason'], loc + '.reason')
        units[pair] = status
    require(bool(units), 'coverage.units: empty inventory')
    complete = all(status == 'reviewed' for status in units.values())
    require(cov['status'] == ('complete' if complete else 'partial'), 'coverage.status: inconsistent with inventory')

    def provenance(value, loc):
        require(isinstance(value, list) and bool(value), loc + ': expected nonempty array')
        for i, ref in enumerate(value):
            p = f'{loc}[{i}]'
            fields(ref, 'source_id locator quote', p)
            text(ref['source_id'], p + '.source_id')
            text(ref['locator'], p + '.locator')
            require(units.get((ref['source_id'], ref['locator'])) == 'reviewed', p + ': not a reviewed inventory unit')
            if ref['quote'] is not None:
                text(ref['quote'], p + '.quote')

    ids = set()
    for i, entity in rows(graph['entities'], 'entities'):
        loc = f'entities[{i}]'
        fields(entity, 'id type properties provenance', loc)
        for key in ('id', 'type'):
            text(entity[key], loc + '.' + key)
        require(entity['id'] not in ids, loc + ': duplicate entity ID')
        ids.add(entity['id'])
        require(isinstance(entity['properties'], dict), loc + '.properties: expected object')
        provenance(entity['provenance'], loc + '.provenance')

    edges = set()
    for i, relation in rows(graph['relations'], 'relations'):
        loc = f'relations[{i}]'
        fields(relation, 'type source_id target_id scope properties provenance', loc)
        for key in ('type', 'source_id', 'target_id', 'scope'):
            text(relation[key], loc + '.' + key)
        require(relation['source_id'] in ids and relation['target_id'] in ids, loc + ': dangling endpoint')
        pair = tuple(relation[key] for key in ('type', 'source_id', 'target_id', 'scope'))
        require(pair not in edges, loc + ': duplicate scoped edge')
        edges.add(pair)
        require(isinstance(relation['properties'], dict), loc + '.properties: expected object')
        provenance(relation['provenance'], loc + '.provenance')

    for i, held in rows(graph['held'], 'held'):
        loc = f'held[{i}]'
        fields(held, 'claim status reason relation provenance', loc)
        for key in ('claim', 'reason'):
            text(held[key], loc + '.' + key)
        require(held['status'] in ('historical', 'unresolved', 'rejected'), loc + ': invalid status')
        rel = held['relation']
        if rel is not None:
            fields(rel, 'type source_id target_id scope', loc + '.relation')
            for key in rel:
                text(rel[key], loc + '.relation.' + key)
            require(rel['source_id'] in ids and rel['target_id'] in ids, loc + ': dangling held endpoint')
            require(tuple(rel[key] for key in ('type', 'source_id', 'target_id', 'scope')) not in edges, loc + ': accepted and held edge overlap')
        provenance(held['provenance'], loc + '.provenance')


def main():
    try:
        require(len(sys.argv) <= 2, 'usage: validate_graph.py [graph.json|-]')
        if len(sys.argv) == 2 and sys.argv[1] != '-':
            with open(sys.argv[1], 'r', encoding='utf-8') as handle:
                graph = json.load(handle, object_pairs_hook=object_pairs, parse_constant=reject_constant)
        else:
            graph = json.load(sys.stdin, object_pairs_hook=object_pairs, parse_constant=reject_constant)
        validate(graph)
    except (ValueError, OSError, RecursionError) as exc:
        print(f'INVALID: {exc}', file=sys.stderr)
        return 1
    print('OK: structural checks passed; source meaning not checked')
    return 0


if __name__ == '__main__':
    sys.exit(main())
