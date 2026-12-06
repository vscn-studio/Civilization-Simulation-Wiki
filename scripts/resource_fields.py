"""Index the writable structure of packaged assets without publishing entire data sets."""
import json
from pathlib import Path

from field_help import HELP


NOTES = json.loads(Path(__file__).with_name('resource-field-help.json').read_text(encoding='utf-8'))


def resource_fields(mod, filename, data, strict=True):
    group = filename.split('/')[0]
    if filename == 'configlib-patches.json':
        return {}
    if group == 'transformations' and data == {}:
        return {'{}': '当前文件没有为特定物品覆盖摆放方式。需要调整时，可参照同组非空文件，以物品代码指定位置、旋转与缩放。'}
    rows = {}

    def visit(value, path, field):
        key = path or '[]'
        special = NOTES.get(mod, {})
        note = special.get(filename+'/'+path) or special.get(field) or NOTES['common'].get(field)
        if mod in ('grasstoropes','toolsmith','toolsmithweapons') and not note:
            note = HELP['ToolsmithPartsStats.json'].get(field)
        if path and field != 'DataSource' and (field.lower() in ('sources','source','bedsources','sourceurl','evidence','dependencies','archiveurl') or field.lower().endswith(('source','sha256'))):
            return
        scalar_list = isinstance(value,list) and all(not isinstance(item,(dict,list)) for item in value)
        if path and (note or not isinstance(value,(dict,list)) or not value or scalar_list):
            rows[key] = note
        if field in ('IntegrationDomains','Acceptance','SeraphHandling','CapabilityOwner') and mod == 'vsslssmod':
            return
        if field in ('GroupingCodes','attachmentBoxes','attributes','uvsHigh','uvsLow','textureMapping') and note:
            return
        if mod == 'roughseas' and field in ('densities','alike','unslowingArmourKg','containerKg','remaps','joulesPerDamage','variation','bedsources'):
            return
        if isinstance(value, list):
            if not path and not any(isinstance(x,dict) for x in value):
                rows[key] = ('每项是一条物品代码匹配式，决定哪些工具归入本文件所指的类别。'
                             if group=='toolsmith' else special.get(filename+'/[]'))
            for item in value:
                if isinstance(item,(dict,list)):
                    visit(item, path+'[]', field if isinstance(item,list) else '')
            return
        if not isinstance(value,dict):
            return
        for k, item in value.items():
            part = k
            if mod == 'vsslssmod' and field == 'Exclusions':
                rows['Exclusions.*'] = '键为排除的物品代码或匹配式，值为排除原因。命中时跳过营养回退。'
                continue
            if mod == 'vsslssmod' and field == 'CategoryBaselines':
                part = '*'
            if mod=='vsinstrumentsredux' and filename=='drum-durations.json':
                rows['音符编号'] = '键为打击乐音符编号，值为播放该音符的持续时间。'
                continue
            if ((mod in ('foodshelves','purposefulstorage') and group=='transformations' and (not path or ':' in k))
                or (mod=='carryon' and field in ('transformGroups','itemPoseGroups'))
                or (mod=='roughseas' and ((filename=='vessels/materials.json' and not path) or field in ('tools','stages','loops','models','joulesPerDamage','variation')))
                or (mod=='vsslssmod' and field=='Dependencies')):
                part='*'
            full = path+'.'+part if path else part
            if mod=='roughseas' and filename in ('vessels/canoebarks.json','vessels/notwood.json','remaps.json') and not path:
                rows['*'] = special[filename+'/*']
                continue
            if mod in ('foodshelves','purposefulstorage') and group=='transformations' and ':' in field and not isinstance(item,dict):
                continue
            if mod=='carryon' and field=='itemPoseGroups':
                rows[full] = '键为匹配的物品代码，值为该物品采用的持握姿态组名。'
                continue
            if mod=='roughseas' and filename=='vessels/woodrecipes.json' and field=='ingredients':
                full=path+'.*'
            visit(item,full,part)

    visit(data,'','')
    missing=[key for key,value in rows.items() if not value]
    if strict and missing:
        raise ValueError(f'Missing packaged field help: {mod}/{filename} {missing}')
    return rows
