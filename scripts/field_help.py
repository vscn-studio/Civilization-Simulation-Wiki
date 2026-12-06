"""Resolve each public field to a reviewed explanation or to its package's own help."""
import json
import re
from pathlib import Path

from config_semantics import LABELS


HELP = json.loads(Path(__file__).with_name('field-help.json').read_text(encoding='utf-8'))


def normalized(path):
    return '/'.join('[]' if part.isdecimal() else part.replace('~1', '/').replace('~0', '~')
                    for part in path.strip('/').split('/'))


def meaning(name, path, schema, document):
    key = normalized(path)
    parts = key.split('/')
    leaf = parts[-2] if parts[-1] == '[]' else parts[-1]
    rules = HELP.get(name, {})
    if key in rules:
        return rules[key]
    if leaf in rules:
        return rules[leaf]
    if name == 'vsslssmod.Server.json':
        label = LABELS.get(parts[0] if parts[0] in ('CarrionPathogens', 'AnimalWastePathogens') else leaf)
        if label:
            return (label + '，此条指定 ' + leaf + ' 的相对负荷。') if parts[0] in ('CarrionPathogens', 'AnimalWastePathogens') else label
    desc = schema.get(leaf)
    if desc:
        return desc
    if leaf in ('ConfigVersion', 'SchemaVersion'):
        return '文件结构的版本号，供模组识别或迁移旧设置。'
    parent = document
    for part in path.strip('/').split('/')[:-1]:
        token = part.replace('~1', '/').replace('~0', '~')
        parent = parent.get(token) if isinstance(parent, dict) else (parent[int(token)] if isinstance(parent, list) and token.isdecimal() else None)
    if isinstance(parent, dict) and isinstance(parent.get(leaf), str) and (leaf.lower().startswith(('description_', 'comment')) or leaf.lower().endswith(('description', '_comment')) or leaf == 'ReadMe'):
        return '作者附带的阅读说明。调整同组的设置值即可，修改这段文字不会改变玩法。'
    if isinstance(parent, dict):
        for candidate in (leaf+'Description', leaf+'_Comment', 'Comment'+leaf, 'description_'+leaf):
            note = parent.get(candidate)
            if isinstance(note, str) and note and not re.search(r'(?:https?://|[A-Za-z]:[\\/])', note, re.I):
                return re.sub(r'<br\s*/?>', ' ', note, flags=re.I)
    for pattern, description in rules.items():
        if '*' in pattern and re.fullmatch('/'.join('[^/]+' if segment == '*' else re.escape(segment)
                                                    for segment in pattern.split('/')), key):
            return description
    return None
