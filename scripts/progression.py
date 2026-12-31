"""Build player references from the installed teaching, achievement and technology data."""
import html
import os
import json
import re
import zipfile

from local_inputs import ROOT, required_dir, source_dir
from wiki_content import write_generated


def save(name, lines):
    write_generated(ROOT/'docs/guide'/(name+'.md'), '\n'.join(lines))


def cell(value):
    return html.escape(value, quote=False).replace('|', '&#124;').replace('\n', '<br>')


def generate(manifest, pack):
    mods = {m['slug']: m for m in manifest}
    titles = {m['slug']: m['title'] for m in json.loads(
        (ROOT/'docs/public/data/mod-catalogue.json').read_text(encoding='utf-8'))}

    def link(mod):
        if mod == 'game':
            return '原版'
        return f'[{titles[mod]}](/mods/entries/{mod})'

    def resource(mod, path):
        package = pack/mods[mod]['file']
        if path.endswith('.json'):
            path = 'assets/'+mod+'/'+path
        if package.is_dir():
            return (package/path).read_bytes()
        with zipfile.ZipFile(package) as archive:
            return archive.read(path)

    book = json.loads(resource('vssttmod', 'config/starter.json'))
    # Only publish the reviewed starter, never copy a server author's private drafts.
    config = required_dir('SERAPH_MODCONFIG_DIR') if os.getenv('SERAPH_MODCONFIG_DIR') else pack.parent/'ModConfig'
    instance = config/'vssttmod/questbook.json'
    if instance.exists() and json.loads(instance.read_text(encoding='utf-8-sig')) != book:
        raise ValueError('Review the instance questbook before publishing its differences from starter.json')
    tree = book['Chapters']
    cards = {c['Id']: c for group in tree for c in group['Cards']}
    reading = sum(c['Event'] == 'read' for c in cards.values())
    lines = ['# 领地科技树', '',
             f'按 **N** 打开任务书。当前任务书有 {len(tree)} 个阶段，共 {len(cards)} 张卡片，其中 {reading} 篇是编写指南，{len(cards)-reading} 项计入领地进度。N 同时是[语音发言键](/guide/tools#voice)，建议改绑其中一个。', '',
             '## 怎样完成「营地落成」', '',
             '1. 在左侧选「示例 · 第一夜」。和有建造权的成员分工，在同一领地内建好原版篝火、床和木箱。顺序不限，三项都达成后组合任务会自动完成。',
             '2. 卡片金框表示已经掌握。走近已有设施，等待补查。拆掉设施会保留记录。自定义炉床和模块化床有各自的方块代码，不能替代下表指定的原版设施。',
             '3. 若进度不动，先确认设施在领地内，并检查建造权。本实例优先查询部落领地，再查原版领地。野外和访客只能浏览。详见[科技树设置](/mods/entries/vssttmod#settings)。', '',
             '拖动画布或滚动滚轮浏览，Shift + 滚轮横向移动。点击物品图标查手册。「指令清单」可以搜索并填入聊天框，确认参数后按回车执行。任务书不限制制作，也不发物品奖励。[个人成就](/guide/achievements)单独保存。', '']
    for group in tree:
        lines += ['## '+cell(group['Name']), '', cell(group['Theme']).rstrip('。')+f'，共 {len(group["Cards"])} 项。', '',
                  '| 技术 | 建议衔接 | 目标与提示 |', '| --- | --- | --- |']
        for card in group['Cards']:
            prev = cards[card['Parent']]['Title'] if card['Parent'] else '起点'
            related = '、'.join(link(m) for m in card['Mods'] if m in mods)
            detail = cell(card['Goal'])+'<br>'+cell(card['Tip'] or '阅读指南，不计入领地进度')
            if card['Event'] == 'structure':
                detail += '<br>匹配方块 ' + '、'.join('<code>'+cell(code)+'</code>' for code in card['Codes'])
            if card['Event'] == 'all':
                detail += '<br>需完成'+'、'.join('「'+cell(cards[key]['Title'])+'」' for key in card['Codes'])
            if related:
                detail += '<br>关联模组：'+related
            lines.append(f'| {cell(card["Title"])} | {cell(prev)} | {detail} |')
        lines.append('')
    lines += ['## 编辑与发布', '',
              '有 `controlserver` 权限的管理员可在 N 键窗口点「编辑」，添加阶段和分支，在「判定与物品」中选择匹配代码。先应用到草稿，确认后再「保存并发布」，在线玩家将收到更新。退出世界前请发布需要保留的修改。', '',
              '服务端使用 `ModConfig/vssttmod/questbook.json`。首次启动缺少文件时生成示例任务书，发布时保留上一版 `questbook.json.bak`。更换任务书前先备份，手动替换后重启。']
    save('technology', lines)

    # The icon column can differ across builds. Compare every other field,
    # including chapter headings, identifiers, conditions and mod gates.
    folder = source_dir('SERAPH_ACHIEVEMENTS_SOURCE', 'Seraph Achievements')
    journal = (folder/'src/achievements.txt').read_text(encoding='utf-8-sig')
    dll = resource('vssamod', 'vssamod.dll')
    first = dll.index(journal.splitlines()[0].encode())
    length = int.from_bytes(dll[first-4:first], 'little')
    embedded = dll[first:first+length].decode('utf-8').splitlines()
    def text_fields(row):
        fields = row.split('|')
        return fields[:1] + fields[2:]

    if list(map(text_fields, embedded)) != list(map(text_fields, journal.splitlines())):
        raise ValueError('Achievement journal differs from installed package')

    def visible(row):
        gate = row.split('|')[6:]
        if not gate or gate[0] == '!lore':
            return True
        return gate[0].lstrip('@~') in mods and (gate[0] != '~yttenhancedinteractionfiltering' or 'yangtransport' in mods)

    total = sum('|' in row for row in embedded)
    embedded = [row for row in embedded if visible(row)]
    count = sum('|' in row for row in embedded)
    lines = ['# 个人成就与生存统计', '',
             f'按 **L** 打开记录。安装包共 {total} 项成就，下表按当前模组筛选出 **{count} 项**。部分条目还要求世界开启传说。游戏按两端实际启用的内容显示，「此卷已毕」只计算当前可见的其余成就。', '',
             '左侧列出累计生存时长、行程、采集、建造和战斗等统计，向下滚动看明细。右侧可按成就名、条件、章节或模组搜索，支持中英文混搜。试试输入「sharp 燧石」，获得燧石即可达成「金石初鸣」。', '',
             '点右下角的解锁提示或聊天中的成就名可定位详情。鼠标被锁定时先按 Alt。成就按玩家和世界保存，与[领地科技树](/guide/technology)的共享任务分开。', '',
             '迁移时请同时备份世界存档和服务端 `ModConfig/vssamod-lifetime-stats.json`。后者保存同一数据目录下各世界共用的累计统计。', '']
    for row in embedded:
        if row.startswith('# '):
            lines += ['', '#'+row, '', '| 分支 | 成就 | 达成条件 | 适用内容 |', '| --- | --- | --- | --- |']
        elif row.startswith('>'):
            branch = row[1:]
        elif '|' in row:
            ident, _, _, title, goal, _, *gates = row.split('|')
            gate = gates[0] if gates else ''
            source = '原版传说' if gate == '!lore' else link(gate.lstrip('@~') or 'game')
            lines.append(f'| {cell(branch)} | {cell(title)}<br><code>{cell(ident)}</code> | {cell(goal)} | {source} |')
    save('achievements', lines)

    guide = 'seraphguidepackage'
    lang = json.loads(resource(guide, 'lang/zh-cn.json'))
    scenes = json.loads(resource(guide, 'config/seraphguide/workshops.json'))
    chapters = json.loads(resource(guide, 'config/chapters.json'))
    active = [s for s in scenes if s['Mod'] == 'game' or s['Mod'] in mods]
    keys = {'shift':'Shift', 'ctrl':'Ctrl', 'secondarymouse':'右键', 'toolmodeselect':'工具模式键（F）',
            'cottageindustry-barrel':'家庭工坊木桶键', 'rkncrafting.start':'RKN 制作键'}

    def localize(key):
        value = lang[key.split(':')[-1]]
        return cell(re.sub(r'<hk>(.*?)</hk>', lambda m: keys[m[1]], value))

    lines = ['# 手册实操教程', '',
             f'按 H 搜索物品或主题，在页面顶部选择「开始教程」。本页按整合包已安装的模组筛选了 {len(active)} 个实操示范。右上角跟踪当前目标，按键以你的控制设置为准。', '',
             '步骤没推进时，检查物品是否拿在指定的手上、准星是否对准目标、成品是否已放进背包。首次保护的使用限制见[新手入门](/guide/start#protection)。', '']
    for chapter in chapters:
        selected = [s for s in active if s['Chapter'] == chapter['Id']]
        if not selected:
            continue
        lines += ['## '+cell(lang['chapter-'+chapter['Id']]), '']
        for scene in selected:
            lines += ['### '+localize(scene['Title']), '', link(scene['Mod']), '']
            if scene['Mod'] == 'immersivemaps':
                lines += ['本包使用纸图扩展。主手持空白图，副手持木炭笔，右键完成首次绘制。标记、挂图与拓印请按[纸质地图操作](/guide/civilization#maps)完成。', '']
            else:
                lines.extend(f'{i}. '+localize(step['Text']) for i, step in enumerate(scene['Steps'], 1))
                lines.append('')
    if sum(l.startswith('### ') for l in lines) != len(active):
        raise ValueError('Workshop missing chapter')
    save('workshops', lines)
