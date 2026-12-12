"""Opt-in local, immutable design examples. Evidence is reported, not attested."""

import json
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

SURFACES = {"marketing", "product-ui", "reading", "data-ui", "native-mobile", "immersive"}
KINDS = {"visual", "typography", "responsive", "accessibility", "behavior"}
STATUSES = {"passed", "failed", "blocked", "not-run", "source-only"}


def library_path(value=None):
    value = value if value is not None else os.environ.get("FRONTEND_HARNESS_LIBRARY")
    return Path(value).expanduser().resolve() if value else None


def _text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a nonempty string")
    if len(value) > 8000 or any(ord(c) < 32 and c not in '\n\t' for c in value):
        raise ValueError(f"invalid {label}")
    if re.search(r'-----BEGIN .*PRIVATE KEY-----|\b(?:api[_-]?key|password|secret|access[_-]?token)\s*[:=]\s*\S+|\bsk-[A-Za-z0-9]{16,}', value, re.I):
        raise ValueError(f'{label} appears to contain secret material; sanitize the proposal')
    return value


def _keys(value, required, optional=()):
    if not isinstance(value, dict) or set(value) - set(required) - set(optional) or set(required) - set(value):
        raise ValueError(f"expected fields: {', '.join(required)}")


def validate(proposal, bundled):
    """Validate reusable material; declarations cannot prove absence of private data."""
    from .catalog import PAIRS, luminance
    _keys(proposal, ('fonts', 'directions', 'status', 'provenance', 'evidence'))
    if proposal['status'] not in ('candidate', 'verified'):
        raise ValueError('status must be candidate or verified')
    provenance = proposal['provenance']
    _keys(provenance, ('original', 'sanitized', 'summary'))
    if provenance['original'] is not True or provenance['sanitized'] is not True:
        raise ValueError('provenance must declare original and sanitized true; omit client data and secrets')
    _text(provenance['summary'], 'provenance summary')
    evidence = proposal['evidence']
    if not isinstance(evidence, list) or not evidence:
        raise ValueError('evidence must be a nonempty list of reported observations')
    seen_kinds = set()
    for item in evidence:
        _keys(item, ('kind', 'status', 'note'))
        if not isinstance(item['kind'], str) or item['kind'] not in KINDS or item['kind'] in seen_kinds:
            raise ValueError('unsupported or repeated evidence kind')
        if not isinstance(item['status'], str) or item['status'] not in STATUSES:
            raise ValueError('unsupported evidence status')
        seen_kinds.add(item['kind'])
        _text(item['note'], 'evidence note')
    if proposal['status'] == 'verified':
        passed = {e['kind'] for e in evidence if e['status'] == 'passed'}
        if not {'visual', 'typography', 'responsive', 'accessibility'} <= passed or any(e['status'] != 'passed' for e in evidence):
            raise ValueError('verified requires passed visual, typography, responsive and accessibility evidence, with no unresolved checks')
    fonts = proposal['fonts']
    if not isinstance(fonts, dict) or not fonts:
        raise ValueError('fonts must be a nonempty object')
    for name, url in fonts.items():
        _text(name, 'font name')
        if not re.fullmatch(r'[\w][\w .-]{0,79}', name):
            raise ValueError('font names must be plain family names without CSS syntax')
        _text(url, 'font source')
        parts = urlsplit(url)
        if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password or parts.query or parts.fragment or any(c.isspace() for c in url):
            raise ValueError('font sources must be public HTTPS URLs without credentials, query or fragment')
        if name in bundled['fonts'] and bundled['fonts'][name] != url:
            raise ValueError(f'font source conflicts with bundled font: {name}')
    directions = proposal['directions']
    if not isinstance(directions, list) or len(directions) != 1:
        raise ValueError('directions must contain exactly one direction per input')
    seen = {item['id'] for item in bundled['directions']}
    used = set()
    for direction in directions:
        _keys(direction, ('id', 'surface', 'context', 'typography', 'palette', 'distribution', 'layout'))
        name = _text(direction['id'], 'direction id')
        if not re.fullmatch(r'[a-z][a-z0-9-]{1,79}', name) or name in seen:
            raise ValueError(f'invalid, repeated or bundled direction id: {name}')
        seen.add(name)
        if not isinstance(direction['surface'], str) or direction['surface'] not in SURFACES:
            raise ValueError('unknown surface')
        for key in ('context', 'distribution', 'layout'):
            _text(direction[key], key)
        typography = direction['typography']
        _keys(typography, ('heading', 'body'), ('data',))
        for font in typography.values():
            if not isinstance(font, str) or font not in fonts:
                raise ValueError('every typography font needs an explicit source')
            used.add(font)
        palette = direction['palette']
        _keys(palette, ('canvas', 'surface', 'text', 'muted', 'action', 'action_text'))
        for color in palette.values():
            luminance(_text(color, 'palette color'))
        for foreground, background in PAIRS:
            dark, light = sorted((luminance(palette[foreground]), luminance(palette[background])))
            if (light + .05) / (dark + .05) < 4.5:
                raise ValueError(f'{name}: {foreground}/{background} contrast below 4.5')
    if set(fonts) != used:
        raise ValueError('omit unused fonts')
    return proposal


def _read(path):
    try:
        return json.loads(path.read_text(encoding='utf-8-sig'))
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise ValueError(f'invalid library JSON: {path.name}: {exc}') from exc


def entries(path, bundled):
    if path is None or not path.exists():
        return []
    if not path.is_dir():
        raise ValueError('library must be a directory')
    result = []
    for file in sorted(path.glob('*.json')):
        entry = validate(_read(file), bundled)
        if len(entry['directions']) != 1 or file.stem != entry['directions'][0]['id']:
            raise ValueError(f'library filename must match its single direction id: {file.name}')
        result.append(entry)
    return result


def learn(input_path, path, bundled):
    if path is None:
        raise ValueError('learning requires --library PATH or FRONTEND_HARNESS_LIBRARY')
    path = Path(path).resolve()
    if path.is_relative_to(Path(__file__).resolve().parent):
        raise ValueError('library must be outside the installed package')
    proposal = validate(_read(Path(input_path)), bundled)
    existing = {entry['directions'][0]['id']: entry for entry in entries(path, bundled)}
    for entry in existing.values():
        for name, url in proposal['fonts'].items():
            if name in entry['fonts'] and entry['fonts'][name] != url:
                raise ValueError(f'font source conflicts with existing library font: {name}')
    pending = []
    for direction in proposal['directions']:
        entry = {**proposal, 'directions': [direction], 'fonts': {
            font: proposal['fonts'][font] for font in dict.fromkeys(direction['typography'].values())}}
        name = direction['id']
        if name in existing and existing[name] != entry:
            raise ValueError(f'immutable library id collision: {name}; use a new id for revisions')
        pending.append((name, entry))
    path.mkdir(parents=True, exist_ok=True)
    results = []
    for name, entry in pending:
        target = path / f'{name}.json'
        temp = None
        try:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path, prefix='.entry-', suffix='.tmp', delete=False) as output:
                temp = Path(output.name)
                output.write(json.dumps(entry, ensure_ascii=False, indent=2) + '\n')
                output.flush()
                os.fsync(output.fileno())
            # Linking a complete file publishes atomically without replacing an existing ID.
            if os.name == 'nt':
                os.rename(temp, target)  # Windows rename is exclusive, unlike POSIX rename.
            else:
                os.link(temp, target)
            status = 'created'
        except FileExistsError:
            if _read(target) != entry:
                raise ValueError(f'immutable library id collision: {name}')
            status = 'unchanged'
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)
        results.append({'id': name, 'result': status, 'path': str(target)})
    return {'library': str(path), 'entries': results, 'evidence_source': 'reported',
            'note': 'Verified is a reported review status, not independent proof. Entries are immutable.'}
