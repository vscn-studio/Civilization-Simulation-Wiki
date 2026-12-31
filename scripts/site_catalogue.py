# -*- coding: utf-8 -*-
"""Reviewed display taxonomy. Categories describe installed features, not enablement."""
import json, html
from pathlib import Path
from wiki_content import ROOT, write_generated, prune_generated
from mod_reference import entry_sections, indexes

GROUPS = {
 '三个核心模组': 'vsscsmod=文明模拟|vsslssmod=生存模拟|vsscpmod=文明兼容补丁',
 '农业、饮食与卫生': 'chinesefarming=中国农耕|icecycle=冰块利用|herbalinfusions=草药浸饮|catchlivestock=捕捉家畜|butchering=屠宰与肉类加工|farmingrevamped=农业改造|fieldsofsalt=盐田|foodshelves=食物架|foragersgamble=野外食物辨识|invfarming=休耕与复耕|longtermfood=长期储存食品|naturalfertilizer=天然肥料|offlinenospoil=离线防腐|ovensmoking=炉内烟熏|primitivesurvival=原始生存|rusticcookery=乡野烹饪|soapandlyecontinued=肥皂与碱液|stickroast=串烤|stonebakeoven=石砌烤炉|tankardsandgoblets=酒杯与高脚杯|wildfarmingfork=野生种植',
 '建筑、工业与工艺': 'survivalcomplements=生存建材补充|freeplace=自由摆放|stonepickaxe=石镐|potterwheelfork=制陶轮|portcullis=闸门与吊桥|immersivewoodworking=木工与树皮|immersivequicklimefork=生石灰煅烧|flowerbeds=花坛|betterbonfires=更好的篝火|modularbeds=模块化床|craftablelocusts=机械蝗虫组装|thetruearchimedesscrew=阿基米德螺旋提水|betternails=钉子制作|bricklayers=砖瓦与陶艺|brickyard=砖厂|candela=灯具|cbr=雕刻方块保留|chiseledwallmounting=雕刻方块墙面安装|chiseltools=雕刻工具|clickuptorches=拾取火把|comfybeds=舒适床铺|cottageindustry=家庭工坊|duncansgrass=草类材料|easybuilding=便捷建造|em=扩展材料|fastpackeddirtpaths=夯土道路|glazedpots=上釉陶罐|grasstoropes=草绳工艺|vscngroundworks=地面施工|spinningwheel=纺纱与纤维工艺|hideracks=皮革加工|kevinsfurniture=家具|loggingmod=伐木与原木加工|oillampsanywhere=油灯放置|purposefulstorage=专用储存|pyrogenesiscontinued=生火工艺|rkncrafting=制作系统|scaffolding=脚手架|smithingplusplus=锻造改进|stonequarryrepckfipil=采石工艺|storagetweaks=储存调整|toolsmith=工具锻造|ashes=灰烬材料|vsroofing=屋顶建造',
 '交通、地图与搬运': 'ziplines=滑索与绳桥|carryon=背负搬运|carried=玩家搬运|cartwrightscaravan=马车与商队|chinesecompass=司南与罗盘|crawlanddive=爬行与潜水|equusferus=野马|immersivemaps=沉浸地图|immersivemapsapi=纸图绘制与导航|jaunt=旅行与移动|mountlogoutguard=坐骑离线保护|shipwright=造船|spyglassfork=望远镜|walkableentities=实体表面行走|yangtransport=Yang 运输系统|yttextendedrails=扩展运输轨道|yttenhancedinteractionfiltering=运输交互兼容',
 '身体、战斗与成长': 'vssttmod=领地科技树|vssamod=个人成就|tranqarrows=麻醉箭|herbalsmokeables=草药熏香|herbalmedicinals=草药药剂|gunsofhistory=历史火器|bloodtrail=血迹追踪|classesremoved=职业限制调整|dead=死亡扩展|downed=倒地系统|progressivebleeding=渐进出血|seraphleveling=技能成长|slowtox=毒性效果|toolsmithweapons=武器锻造',
 '世界、气候与环境': 'flocks=鸟群与迁徙|watersheds=流域生成|betterandimprovedweather2=天气改进|creaturefootsteps=生物脚步|desirepaths=踩踏路径|dynamicseasonaltemperature=季节温度|footprints=足迹|realsmoke=真实烟雾|realisticrapids=真实急流|realisticwater=真实水流|seasonalflowers=季节花卉|terraprety=地形生成|torchesheat=火把热量|visibleoresandminerals=可见矿石',
 '交易、社交与创作': 'vsdirector=摄影与回放|billposting=告示张贴|commercially=商业交易|envelopes=信封与邮件|vsmechanicallocks=机械锁|simplevoicechat=语音聊天|vinconomy=经济系统|vintagecanvas=绘画画布|vsinstrumentsredux=乐器|vsinstrumentsreduxexpansionc=乐器扩展',
 '界面、汉化与客户端工具': 'clothingzfightfix=服装与盔甲闪烁修复|cookui=烹饪助手|seraphguidepackage=实操教学包|seraphguide=新手引导|seraphstatushud=状态图标|autosaveindicator=自动保存提示|betterhandbook=手册改进|extrainfo=额外信息|hudclockpatch=时钟显示补丁|unbindhotkeys=快捷键解绑|vscnlangpack=整合包汉化|vscnlangpackupdater=汉化更新|chineselinebreak=中文换行|fontsettings=字体设置|pinyinsearch=拼音搜索|betterentityinteraction=实体交互改进|precisepickedup=精确拾取|komet=Komet 性能监测与优化',
 '依赖、兼容与管理工具': 'attributerenderinglibrary=属性渲染库|vsimgui=图形界面库|algernonsterrainsampler=地形采样工具|butcheringseraphlevelingcompatibility=屠宰与技能兼容|carryonlib=搬运依赖库|cartcarryonpatch=马车搬运兼容|collisionflowfields=多方块碰撞依赖|evilinteractionrangehack=交互距离兼容|integratedmodmanager=游戏内模组管理|yangcoifix=交互顺序兼容|genelib=遗传系统依赖库|jsonpatcheslib=资源补丁依赖库|launchergoauth=启动器认证|serverbridge=启动器服务器桥接|realsmokeqppatch=烟雾兼容补丁|tandemwaterwheelfix=串联水轮修复'
}

CORE_LINKS = {
 'vsscsmod': '[文明与部落](/guide/civilization) · [机制说明](/guide/civilization-source) · [管理员命令](/admin/commands-full)',
 'vsslssmod': '[玩家入门](/guide/start) · [生存系统](/guide/survival) · [开发者 API](/develop/api)',
 'vsscpmod': '[兼容补丁](/guide/patches) · [机制说明](/guide/patches-source) · [管理员命令](/admin/commands-full)',
}


def dependency_list(row, by_id):
    builtins = {'game': '游戏本体', 'survival': '原版生存', 'creative': '原版创造'}
    labels = []
    for dependency, version in row['dependencies'].items():
        key = dependency.lower()
        target = by_id.get(key)
        name = (f'[{target["title"]}](/mods/entries/{target["slug"]})' if target
                else builtins.get(key, html.escape(dependency)))
        labels.append(name + (' '+html.escape(version) if version not in ('', '*') else ''))
    return '、'.join(labels) or '未列出'


def entry_content(row, pack, by_id):
    lines = ['# ' + row['title'], '', '| 项目 | 内容 |', '| --- | --- |',
             '| 模组名称 | ' + html.escape(row['name']) + ' |',
             '| 模组 ID | <code>' + html.escape(row['id']) + '</code> |',
             '| 模组版本 | ' + html.escape(row['version']) + ' |',
             '| 声明运行端 | ' + row['side'] + ' |',
             '| 声明依赖 | ' + dependency_list(row, by_id) + ' |',
             '| 玩法分类 | ' + row['category'] + ' |', '',
             *entry_sections(row, pack)]
    if row['slug'] in CORE_LINKS:
        lines += ['## 相关教程', '', CORE_LINKS[row['slug']], '']
    if (ROOT/'docs/reference/recipes'/(row['slug']+'.md')).exists():
        lines += ['[配方与游戏内手册](/reference/recipes/' + row['slug'] + ')', '']
    return '\n'.join(lines + ['[返回模组清单](/mods/)', ''])

def main():
    metadata = {}
    for group, listing in GROUPS.items():
        for entry in listing.split('|'):
            slug, title = entry.split('=', 1)
            if slug in metadata: raise ValueError(slug)
            metadata[slug] = (group, title)
    entries = json.loads((ROOT/'scripts/inventory-manifest.json').read_text(encoding='utf-8-sig'))
    for row in entries:
        row['category'], row['title'] = metadata.get(row['slug'], ('待分类的新模组',row['name']))
    order=list(GROUPS)
    entries.sort(key=lambda row:(order.index(row['category']) if row['category'] in order else len(order), row['title']))
    public_entries = [{k: row[k] for k in ('slug','name','id','version','category','title')} for row in entries]
    (ROOT/'docs/public/data/mod-catalogue.json').write_text(json.dumps(public_entries,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    settings = json.loads((ROOT/'scripts/pack-settings.json').read_text(encoding='utf-8'))
    by_id = {r['id'].lower(): r for r in entries}
    for row in entries:
        write_generated(ROOT/'docs/mods/entries'/(row['slug']+'.md'), entry_content(row, settings.get(row['slug'], {}), by_id))
    prune_generated(ROOT/'docs/mods/entries', {r['slug'] for r in entries})
    indexes(public_entries, settings)
    lines=['# 按玩法查找模组','','按中文功能名称、原名或模组代码搜索。分类用于找资料，是否启用仍以服务器实际加载情况为准。','','<ModCatalogue />','','<details><summary>完整分类清单（无需加载查询组件）</summary>','']
    for group in dict.fromkeys(x['category'] for x in entries):
        lines += [f'## {group}','','| 模组 | 原名与代码 | 版本 |','| --- | --- | --- |']
        for r in entries:
            if r['category']==group:
                lines.append(f"| [{r['title']}](/mods/entries/{r['slug']}) | {html.escape(r['name'])}<br>`{r['id']}` | {r['version']} |")
        lines += ['']
    lines += ['</details>']
    write_generated(ROOT/'docs/mods/index.md','\n'.join(lines))
    print(f'catalogue: {len(entries)} mods, {len(set(x["category"] for x in entries))} groups')

if __name__=='__main__': main()
