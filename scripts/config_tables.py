"""Publish editable configuration for installed mods, keeping private instance data local."""
import hashlib
import html
import json
import re

from local_inputs import ROOT, required_dir
from field_help import meaning
from mod_settings import owner_of
from pack_configuration import collect, parse_json5
from wiki_content import prune_generated, write_generated


PRIVATE = re.compile(
    r'password|passwd|secret|token|credential|privatekey|apikey|authkey|connectionstring|webhook|'
    r'endpoint|url|listenprefix|serveraddress|ipaddress|\bhost\b|playeruid|playername|adminuid|'
    r'owneruid|whitelistedplayers|allowedplayers|device(name|id)|directory|path$|device$|^WindowPositions$|serverinstanceid|'
    r'serverprofiles|playervolumeoverrides|persistentchannels|channelid|clientid|blockedplayer|mutedplayer|'
    r'^pinned$|^panels$|^custom$|^chosen$|^profiled$', re.I)
DOC_TYPES = {'str': 'string', 'dict': 'object', 'list': 'array', 'bool': 'boolean',
             'int': 'number', 'float': 'number', 'NoneType': 'null'}
OBSOLETE_FIELDS = {
    'vsslssmod.Server.json': {
        'HandToFoodTransferFraction', 'CleanWaterHandRetention', 'DirtyWaterHandRetention'
    }
}


def esc(s):
    return html.escape(str(s), quote=False).replace('|', '&#124;').replace('`', '&#96;').replace('{{', '&#123;&#123;').replace('\n', '<br>')


def slug(name):
    return hashlib.sha256(name.encode()).hexdigest()[:12]


def config_link(name):
    return f'[{esc(name)}](/reference/configs/{slug(name)})'


def leaves(value, path='', private=False):
    typ = DOC_TYPES[type(value).__name__]
    if private:
        yield path, typ, '已隐藏'
    elif isinstance(value, dict) and value:
        for key, child in value.items():
            part = key.replace('~', '~0').replace('/', '~1')
            yield from leaves(child, path+'/'+part, bool(PRIVATE.search(key)))
    elif isinstance(value, list) and value:
        for i, child in enumerate(value):
            yield from leaves(child, f'{path}/{i}')
    elif isinstance(value, str) and re.search(r'(?:https?|wss?)://|[A-Za-z]:[\\/]|^\\\\|^\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?$', value, re.I):
        yield path, typ, '已隐藏地址或路径'
    else:
        yield path, typ, json.dumps(value, ensure_ascii=False)


def write_page(path, lines):
    write_generated(ROOT/'docs'/path, '\n'.join(lines))


def main():
    cfg = required_dir('SERAPH_MODCONFIG_DIR')
    entries = json.loads((ROOT/'scripts/inventory-manifest.json').read_text(encoding='utf-8'))
    installed = {e['slug']: e for e in entries}
    snapshot = collect(required_dir('SERAPH_MODS_DIR'), entries)
    instance_files = {}
    for path in sorted(cfg.rglob('*.json')):
        relative = path.relative_to(cfg).as_posix()
        owner = owner_of(relative)
        if owner and owner[0] in installed:
            instance_files[relative] = (path, owner)
    parsed = parse_json5([p.read_text(encoding='utf-8-sig') for p, _ in instance_files.values()])
    table = ['# 整合包配置字段表', '', '当前值来自这个整合包实例的 `ModConfig`。点击文件名可查每项设置的作用、类型、实例值及验证步骤。玩家标识、认证信息、设备名称和连接地址已隐藏。当前源码已弃用且不再读取的历史兼容字段不会列出。', '',
             '| 配置文件 | 所属模组 | 使用端 | 字段数 |', '| --- | --- | --- | ---: |']
    core = ['# 已安装 Seraph 配置实值', '', '以下文件来自当前实例。各项发布默认值见[文明配置](/admin/civilization-config)、[生存配置](/admin/survival-config-full)和[文明补丁](/guide/patches)。', '']
    total = 0
    for (name, (_, (mod, side, tutorial))), result in zip(instance_files.items(), parsed):
        if 'error' in result:
            raise ValueError(f"{name}: {result['error']}")
        obsolete = OBSOLETE_FIELDS.get(name, set())
        rows = [row for row in leaves(result['value'])
                if row[0].strip('/').split('/')[-1] not in obsolete]
        total += len(rows)
        snapshot[mod].setdefault('files', []).append(name)
        table.append(f"| {config_link(name)} | [{esc(installed[mod]['name'])}](/mods/entries/{mod}) | {side} | {len(rows)} |")
        body = [f'# {esc(name)}', '', f'[{esc(installed[mod]["name"])}](/mods/entries/{mod}) · {side} · `ModConfig/{name}`', '',
                tutorial, '', '路径用 / 分隔，数组下标从 0 开始。', '',
                '| 字段路径 | 类型 | 当前值 | 作用 |', '| --- | --- | --- | --- |']
        schema = {f[0]: f[4] for d in snapshot[mod]['definitions'] for f in d['fields']}
        fields = []
        for key, typ, value in rows:
            help_text = meaning(name, key, schema, result['value'])
            if not help_text:
                raise ValueError(f'Missing field explanation: {name} {key}')
            fields.append(f'| <code>{esc(key or "/")}</code> | {typ} | <code>{esc(value)}</code> | {esc(help_text)} |')
        write_page(f'reference/configs/{slug(name)}.md', body+fields+['', '[返回全部配置表](/admin/config-tables)'])
        if mod in ('vsscsmod', 'vsscpmod', 'vsslssmod'):
            core.extend([f'## {name}', '', tutorial, '', config_link(name), '', *body[-2:], *fields, ''])
    table[2:2] = [f'已收录 **{len(instance_files)}** 份实例文件，共 **{total}** 行。按模组查可选文件、世界设置与包内参数，见[配置教程总表](/admin/modconfig-inventory)。', '']
    write_page('admin/config-tables.md', table)
    write_page('admin/installed-configs.md', core)
    prune_generated(ROOT/'docs/reference/configs', {slug(n) for n in instance_files})
    (ROOT/'scripts/pack-settings.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    from site_catalogue import main as publish
    publish()
    print(f'{len(instance_files)} instance configuration files, {total} field rows')


if __name__ == '__main__':
    main()
