"""Build player references from the installed teaching, achievement and technology data."""
import html
import json
import re
import zipfile

from local_inputs import ROOT, source_dir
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

    tree = json.loads(resource('vssttmod', 'config/tree.json'))
    cards = {c['Id']: c for group in tree for c in group['Cards']}
    lines = ['# 领地科技树', '',
             f'按 **N** 打开科技树。{len(tree)} 个阶段共 {len(cards)} 项技术，点卡片看条件，按住左键拖动画布。点击聊天中的科技名也能定位。N 同时是[语音发言键](/guide/tools#voice)，建议先改绑其中一个。', '',
             '## 为什么没有记录', '',
             '1. 看领地名和建造权。野外和访客只能浏览。开采按方块位置、狩猎按猎物死亡位置归属，跨界时尤其要注意。',
             '2. 按目标实际操作。在领地里摆出燧石打制面就能记录石器打制，单把刀放进背包没有这个效果。交互类技术在开始交互时记录。',
             '3. 走近已有设施稍候。当前实例每人每 400 毫秒补查 128 格，只查附近 11×11×7 内已加载的方块。拆除后仍保留记录。',
             '4. 组合目标要在同一领地满足全部条件。连线是建议顺序，可以提前建设。缺少内容的卡片不计入可用进度。', '',
             '同一领地有建造权的成员共享记录。科技树不发奖励，也不锁配方。[个人成就](/guide/achievements)单独保存。领地查询顺序见[科技树设置](/mods/entries/vssttmod#settings)。', '']
    for group in tree:
        lines += ['## '+cell(group['Name']), '', cell(group['Theme'])+f'，共 {len(group["Cards"])} 项。', '',
                  '| 技术 | 建议衔接 | 目标与提示 |', '| --- | --- | --- |']
        for card in group['Cards']:
            prev = cards[card['Parent']]['Title'] if card['Parent'] else '起点'
            related = '、'.join(link(m) for m in card['Mods'] if m in mods)
            detail = cell(card['Goal'])+'<br>'+cell(card['Tip'])
            if card['Event'] == 'all':
                detail += '<br>所需技术：'+'、'.join(cell(cards[key]['Title']) for key in card['Codes'])
            if related:
                detail += '<br>关联模组：'+related
            lines.append(f'| {cell(card["Title"])} | {cell(prev)} | {detail} |')
        lines.append('')
    save('technology', lines)

    # Check the complete text against the embedded catalogue before publishing
    # from a checkout that can be newer than the installed mod.
    folder = source_dir('SERAPH_ACHIEVEMENTS_SOURCE', 'Seraph Achievements')
    journal = (folder/'src/achievements.txt').read_text(encoding='utf-8-sig')
    dll = resource('vssamod', 'vssamod.dll')
    first = dll.index(journal.splitlines()[0].encode())
    length = int.from_bytes(dll[first-4:first], 'little')
    embedded = dll[first:first+length].decode('utf-8').splitlines()
    if embedded != journal.splitlines():
        raise ValueError('Achievement journal differs from installed package')
    count = sum('|' in row for row in embedded)
    lines = ['# 个人成就', '',
             f'按 **L** 打开记录，选择左侧卡片查看条件和进度。在顶部输入多个词可同时筛选，例如「原版 燧石」。下表收录包内 {count} 项，按章节和分支排列。', '',
             '个人进度保存在当前世界，达成时屏幕顶部和聊天栏会提示。联动项按客户端或服务端实际启用的模组显示，传说条目还需要世界开启传说。「此卷已毕」只计算当前启用的其余成就。', '',
             '例如，拿到燧石可以达成「点石成刃」。要为部落记录「石器打制」，还要在有建造权的领地摆出打制面。详见[领地科技树](/guide/technology)。', '']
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
                lines += ['本包由文明模拟接管空白地图的绘制与贴附，请按[纸质地图操作](/guide/civilization#maps)完成。', '']
            else:
                lines.extend(f'{i}. '+localize(step['Text']) for i, step in enumerate(scene['Steps'], 1))
                lines.append('')
    if sum(l.startswith('### ') for l in lines) != len(active):
        raise ValueError('Workshop missing chapter')
    save('workshops', lines)
