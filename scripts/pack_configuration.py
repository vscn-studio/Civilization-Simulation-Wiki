"""Extract the configurable fields declared by the installed content packs."""
import json
import re
import subprocess
import zipfile
from pathlib import Path

from local_inputs import ROOT
from field_help import HELP
from resource_fields import resource_fields


def parse_json5(texts):
    result = subprocess.run(
        ['node', str(ROOT/'scripts/parse-json5.mjs')], input=json.dumps(texts),
        capture_output=True, encoding='utf-8', check=True)
    return json.loads(result.stdout)


def settings_rows(data):
    settings = data.get('settings', [])
    if isinstance(settings, list):
        return [s for s in settings if isinstance(s, dict) and 'code' in s]
    return [dict(s, type=kind, code=s.get('name') or code)
            for kind, group in settings.items() if isinstance(group, dict)
            for code, s in group.items() if isinstance(s, dict) and 'default' in s]


def collect(directory, entries):
    snapshot = {}
    pending = []
    resources = []
    languages = {}
    for entry in entries:
        mod = entry['slug']
        path = directory/entry['file']
        archive = None if path.is_dir() else zipfile.ZipFile(path)
        try:
            names = (archive.namelist() if archive else
                     [p.relative_to(path).as_posix() for p in path.rglob('*') if p.is_file()])
            def read(name):
                return (archive.read(name) if archive else (path/name).read_bytes()).decode('utf-8-sig')
            assets = sorted(n for n in names if re.match(r'^assets/[^/]+/config/(?!handbook/).+\.json$', n, re.I))
            configs = [n for n in names if n.lower() == 'worldconfig.json' or n.lower().endswith('/config/configlib-patches.json')]
            snapshot[mod] = {'assets': assets, 'definitions': []}
            for name in assets:
                if name not in configs:
                    resources.append((mod, name, read(name)))
            for name in configs:
                pending.append((mod, name, read(name)))
            if configs or mod in ('vscnlangpack', 'betterchinese'):
                for name in sorted(names):
                    m = re.search(r'assets/(?:[^/]+/)?([^/]+)/lang/(?:worldconfig-)?(en|zh-cn)\.json$', name, re.I)
                    if m:
                        languages.setdefault(m[2].lower(), []).append((m[1], read(name)))
        finally:
            if archive:
                archive.close()
    translations = {}
    for locale in ('en', 'zh-cn'):
        sources = languages.get(locale, [])
        for (domain, _), result in zip(sources, parse_json5([s for _, s in sources])):
            for key, value in result.get('value', {}).items():
                if isinstance(value, str):
                    translations[key if ':' in key else domain+':'+key] = value
    for (mod, name, _), parsed in zip(pending, parse_json5([s for _, _, s in pending])):
        if 'error' in parsed:
            raise ValueError(f"{mod}/{name}: {parsed['error']}")
        data = parsed['value']
        world = name.lower() == 'worldconfig.json'
        options = data.get('worldConfigAttributes', []) if world else settings_rows(data)
        fields = []
        for option in options:
            code = option['code']
            domain = 'game' if world else name.split('/')[1]
            keys = (['worldconfig-'+code, 'worldconfig-'+code.lower()] if world else
                    [option.get('comment'), option.get('ingui'), code+'-comment'])
            description = ''
            for key in filter(None, keys):
                value = translations.get(key if ':' in key else domain+':'+key)
                if value:
                    description = re.sub('<[^>]+>', ' ', value).strip()
                    break
            description = HELP.get('definition:'+mod, {}).get(code, description)
            if not description:
                raise ValueError(f'Missing setting help: {mod}/{code}')
            limits = option.get('range') or option.get('values') or option.get('valuesEnum') or ''
            fields.append([code, option.get('type') or option.get('dataType'), option.get('default'),
                           limits, description, bool(option.get('onlyDuringWorldCreate'))])
        snapshot[mod]['definitions'].append({'file': name, 'world': world, 'fields': fields})
    for (mod,name,_), result in zip(resources, parse_json5([s for _,_,s in resources])):
        if 'error' in result:
            raise ValueError(f"{mod}/{name}: {result['error']}")
        fields = resource_fields(mod, name.split('/config/')[1], result['value'])
        snapshot[mod].setdefault('resourceFields', {})[name] = fields
    return snapshot
