"""Render the mod-by-mod command, configuration and usage reference."""
import json
from pathlib import Path

from config_tables import config_link, esc
from mod_guides import GUIDES
from mod_settings import FILES, OPTIONAL_FIELDS, owner_of
from resource_help import asset_help
from wiki_content import ROOT, write_generated

COMMANDS = json.loads(Path(__file__).with_name('mod-commands.json').read_text(encoding='utf-8'))

ROOT_ALIASES = {'/vsscsmod': '/vscncs', '/probe': '/lithosprobe', '/smithingplus': '/sp',
                '/vinconomy': '/vincon', '/adjustLandformSmoothing': '/als',
                '/setMultiPartRenderingRotation': '/smprr', '/setMultiPartRenderingOffset': '/smpro',
                '/changeToolsmithAttribute': '/cta', '/printAttributesToLog': '/pa'}
SUB_ALIASES = {'/smithingplus': {'crucible': 'cr', 'completeHeldWorkItem': 'cmp', 'setBoolAttribute': 'setb',
                                 'setDurability': 'dur', 'breakHeld': 'brk'},
               '/svc': {'channelnamelength': 'setchannelnamelength'}}


def example_cell(example):
    parts = example.split()
    root = parts[0]
    if len(parts) > 1:
        parts[1] = SUB_ALIASES.get(root, {}).get(parts[1], parts[1])
    parts[0] = ROOT_ALIASES.get(root, root)
    alias = ' '.join(parts)
    return code(example) if alias == example else code(example)+'<br>别名 '+code(alias)


def code(value):
    return '<code>'+esc(value)+'</code>'


def as_text(value):
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def configuration(mod, pack):
    actual = pack.get('files', [])
    entries = [(config_link(name), *owner_of(name)[1:]) for name in actual]
    for name, side, tutorial in FILES.get(mod, []):
        if '*' not in name and name not in actual:
            entries.append((code(name)+'（本实例未生成）', side, tutorial))
    lines = []
    if entries:
        lines += ['文件名相对于实例的 `ModConfig/`。', '', '| 文件 | 使用端 | 修改与验证 |', '| --- | --- | --- |']
        lines += [f'| {link} | {side} | {tutorial} |' for link, side, tutorial in entries]
        lines += ['']
    if mod == 'fontsettings':
        lines += ['在游戏设置中选择系统字体。选择保存在客户端游戏设置中。', '']
    for name, _, _ in FILES.get(mod, []):
        if name in OPTIONAL_FIELDS and name not in actual:
            lines += ['### '+name, '', '| 字段 | 默认值或计量基准 | 作用 |', '| --- | --- | --- |']
            lines.extend(f'| {code(k)} | {esc(default)} | {esc(note)} |' for k,default,note in OPTIONAL_FIELDS[name])
            if name == 'vsslssmod.Foods.json':
                lines += ['', '食品与类别基准共用[包内模板的逐字段单位](#food-template-fields)。从完整模板开始修改，并用[食物校准表](/develop/food-calibration)核对数值。']
            lines.append('')
    if mod == 'vscnlangpack':
        lines += ['更新选项与[汉化包更新器](/mods/entries/vscnlangpackupdater#settings)共用。', '']
    if mod == 'betterhandbook':
        lines += ['个人书签由手册保存在 `ModConfig/betterhandbook-bookmarks.json`。增删书签请使用手册界面。', '']
    if mod == 'simplevoicechat':
        lines += ['`SimpleVoiceChat.Audit.json` 为管理操作的审计记录。调整保留条数请使用服务端配置的 AuditRetention。', '']
    for definition in pack.get('definitions', []):
        world = definition['world']
        lines += ['### '+('世界创建与世界设置' if world else '包内 ConfigLib 参数'), '',
                  ('创建世界时在自定义选项中选择下列值。表中列出安装包声明的默认值，已有世界读取自己的设置。' if world else
                   '以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。'), '',
                  '| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |', '| --- | --- | --- | --- | --- |']
        for key, typ, val, limits, desc, create_only in definition['fields']:
            note = desc + ('（仅建世界时设置）' if create_only else '')
            lines.append(f'| {code(key)} | {esc(typ)} | {code(as_text(val))} | {esc(as_text(limits)) or "—"} | {esc(note)} |')
        lines += ['']
    assets = pack.get('assets', [])
    if assets:
        lines += ['### 包内配置资源', '', '路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。', '']
        groups = {}
        for name in assets:
            fields = tuple(sorted(pack.get('resourceFields', {}).get(name, {}).items()))
            groups.setdefault(fields, []).append(name)
        for fields, names in groups.items():
            summary = names[0] if len(names) == 1 else names[0]+' 等 '+str(len(names))+' 个同结构文件'
            anchor = ' id="food-template-fields"' if 'assets/vsslssmod/config/foods.json' in names else ''
            lines += ['<details><summary'+anchor+'>'+esc(summary)+'</summary>', '', '| 资源文件 | 作用 |','| --- | --- |']
            lines.extend(f'| {code(name)} | {esc(asset_help(name))} |' for name in names)
            if fields:
                lines += ['', '| 资源中的字段 | 作用 |', '| --- | --- |']
                lines.extend(f'| {code(key)} | {esc(help_text)} |' for key,help_text in fields)
            lines += ['', '</details>', '']
    if not entries:
        lines[0:0] = ['当前版本未发现独立的实例配置文件。', '']
    return lines


def entry_sections(row, pack):
    mod = row['slug']
    guide = GUIDES[mod]
    lines = ['## 使用教程 {#guide}', '', guide, '', '## 配置教程 {#settings}', '', *configuration(mod, pack),
             '## 聊天指令 {#commands}', '']
    commands = COMMANDS.get(mod, [])
    if commands:
        lines += ['在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。', '']
        if mod == 'seraphleveling':
            lines += ['武器专长和稳定瞄准的扩展指令需要 Combat Overhaul 兼容。当前整合包未安装 Combat Overhaul。', '']
        lines += ['| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |', '| --- | --- | --- | --- |']
        lines.extend(f'| {code(cmd)} | {esc(role)} | {esc(desc)} | {example_cell(example)} |' for cmd, role, desc, example in commands)
    else:
        lines += ['本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。'+('管理钥匙权限可在配置中切换原版加固授权指令。' if mod == 'vsmechanicallocks' else '')]
    return lines+['']


def indexes(rows, settings):
    registered = [COMMANDS[r['slug']] for r in rows if COMMANDS.get(r['slug'])]
    commands = ['# 整合包指令参考', '', f'本站收录了 {len(registered)} 个模组的聊天指令。下表按模组列出入口，点击模组名可查看共 {sum(map(len,registered))} 条指令与具体用法，包含分列的子指令和需要兼容模组的操作。每条列出功能、权限、参数和输入示例。', '',
                '在聊天框输入完整指令。以斜线开头的是服务端指令，以英文句点开头的是客户端指令。用 `/help` 和 `.help` 可查看所在世界和本机开放的命令。', '']
    config = ['# 按模组查配置与教程', '', '所有文件名相对于游戏数据目录的 `ModConfig/`。点击文件名可查看本实例字段值，点击模组名可查看编辑步骤、包内参数与验证方法。', '',
              '[配置修改流程](/pack/configuration) · [全部实例字段表](/admin/config-tables)', '']
    for category in dict.fromkeys(r['category'] for r in rows):
        commands += [f'## {category}', '', '| 模组 | 可用命令入口 |', '| --- | --- |']
        config += [f'## {category}', '', '| 模组 | 实例配置文件及其他入口 |', '| --- | --- |']
        for row in (r for r in rows if r['category'] == category):
            mod = row['slug']
            cmd = COMMANDS.get(mod, [])
            roots = dict.fromkeys(c.split()[0] for c, _, _, _ in cmd)
            roots.update(dict.fromkeys(ROOT_ALIASES[c] for c in list(roots) if c in ROOT_ALIASES))
            commands.append(f'| [{row["title"]}](/mods/entries/{mod}#commands) | '+('、'.join(code(s) for s in roots) or '未收录独立指令')+' |')
            pack = settings.get(mod, {})
            files = pack.get('files', [])
            links = [config_link(name) for name in files]
            links += [code(name)+'（未生成）' for name, _, _ in FILES.get(mod, []) if '*' not in name and name not in files]
            if pack.get('definitions') or pack.get('assets'):
                links.append('包内参数或资源见模组页')
            config.append(f'| [{row["title"]}](/mods/entries/{mod}#settings) | '+('、'.join(links) or '无独立实例配置')+' |')
        commands += ['']
        config += ['']
    write_generated(ROOT/'docs/admin/commands-full.md', '\n'.join(commands))
    write_generated(ROOT/'docs/admin/modconfig-inventory.md', '\n'.join(config))
