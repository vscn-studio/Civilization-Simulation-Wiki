"""Index the writable structure of packaged assets without publishing entire data sets."""
import json
from pathlib import Path

from field_help import HELP


NOTES = json.loads(Path(__file__).with_name('resource-field-help.json').read_text(encoding='utf-8'))


def resource_fields(mod, filename, data, strict=True):
    group = filename.split('/')[0]
    if filename == 'configlib-patches.json':
        return {}
    if mod == 'vssttmod' and filename == 'commands-zh-cn.json':
        return {'指令或子指令': '键为指令，值为清单使用的中文说明。可用指令由游戏按已加载的模组及玩家权限提供。'}
    if mod == 'gunsofhistory' and filename == 'woods.json' and isinstance(data, dict):
        return {'木材代码': '按木材代码映射枪械系统使用的对应参数倍率。'}
    if mod == 'yangtransport' and filename == 'refrigerants.json' and isinstance(data, dict):
        return {'制冷剂代码': '按冰类物品代码指定运输系统制冷设备使用的冷却值。'}
    if mod == 'yangtransport' and filename == 'trackmaterialspeeds.json' and isinstance(data, dict):
        return {f'{rail}.{material}': '该轨道类型使用此材料时的车辆运行速度。'
                for rail, materials in data.items() if isinstance(materials, dict)
                for material in materials}
    if mod == 'collisionflowfields' and filename == 'imm.json':
        return {'Dependencies': '声明需要检测的模组兼容关系、判定条件和建议的解决方案。'}
    if group == 'transformations' and data == {}:
        return {'{}': '当前文件没有为特定物品覆盖摆放方式。需要调整时，可参照同组非空文件，以物品代码指定位置、旋转与缩放。'}
    rows = {}

    def visit(value, path, field):
        key = path or '[]'
        special = NOTES.get(mod, {})
        note = special.get(filename+'/'+path)
        if not note:
            note = special.get(filename+'/*')
        if not note and path:
            section = path.split('.', 1)[0].split('[', 1)[0]
            note = special.get(filename+'/'+section)
            # The section contains named effects or visual settings. Keep the
            # section description once and show the shipped values on its leaves.
            if (note and path != section and '[]' not in path and
                    mod in ('herbalinfusions', 'herbalmedicinals', 'herbalsmokeables')):
                if isinstance(value, dict) and value:
                    note = None
                elif not isinstance(value, list) or all(not isinstance(v, (list,dict)) for v in value):
                    note = '包内值为 '+json.dumps(value, ensure_ascii=False)+'。'
        if (not note and mod == 'carried' and filename.startswith('carryanimations/')
                and '.elements.' in path and isinstance(value, dict)):
            note = '此骨骼部件在该关键帧中的姿态参数。'
        if not note and mod == 'carried' and filename.startswith('carrytypes/'):
            if field in ('carrierWalkAnim', 'carrierIdleAnim', 'carriedAnim', 'carriedIdleAnim'):
                note = '该搬运姿势对应的行走或静止动画代码。'
            elif field in ('seatForward', 'seatUp', 'seatRight', 'anchorForward', 'anchorUp', 'anchorRight',
                           'swayPivot', 'eyeHeight', 'eyeForward', 'eyeLeft'):
                note = '搬运姿势中玩家座位、锚点或视点相对模型的偏移。'
            elif field == 'sideBySide':
                note = '搬运时两名玩家是否并排站位。'
            elif field == 'handHold':
                note = '此姿势使用牵手站位。'
            elif field == 'sizeProfiles':
                note = '按被搬运玩家体型调整座位、锚点和姿势的配置组。'
            elif field == 'sizeRatio':
                note = '该组姿势适用的体型比例。'
            elif field == 'values':
                note = '该体型比例下的位置、视点和摆动参数。'
            elif '.sizeProfiles[].values.' in path:
                note = '此体型比例下搬运位置或视点参数的覆盖值。'
            elif field == 'poses':
                note = '该体型比例下搬运者与被搬运者的骨骼姿势覆盖。'
            elif '.poses.' in path:
                note = '此骨骼部件的姿势变换参数。'
        note = note or special.get(field) or NOTES['common'].get(field)
        if not note and mod == 'vsimgui' and filename == 'defaultstyle.json':
            if field.startswith('Padding'):
                note = '界面区域内边距的像素值。'
            elif field.startswith('Spacing'):
                note = '界面元素之间的间距像素值。'
            elif field.startswith('Border'):
                note = '界面控件边框宽度。'
            elif field.startswith('Rounding'):
                note = '界面控件圆角半径。'
            elif field.startswith('Size'):
                note = '界面控件的尺寸参数。'
            elif field.startswith('Align'):
                note = '界面文本的对齐位置。'
            elif field.startswith('Color'):
                note = '界面调色板中对应控件状态的颜色值。'
            elif field.startswith('Font'):
                note = '界面使用的字体名称或字号。'
            elif field.startswith('AntiAliased'):
                note = '界面绘制抗锯齿设置。'
            elif field.startswith('Hover'):
                note = '鼠标悬停和提示显示时序设置。'
            elif field in ('Alpha', 'DisabledAlpha'):
                note = '界面整体或禁用控件的不透明度。'
            elif field in ('CurveTessellationTol', 'CircleTessellationMaxError'):
                note = '曲线或圆形绘制的细分误差参数。'
            elif field == 'LogSliderDeadzone':
                note = '对数滑块起始区间参数。'
            elif field == 'MouseCursorScale':
                note = '鼠标光标缩放比例。'
            elif field == 'TabMinWidthForCloseButton':
                note = '显示页签关闭按钮所需的最小宽度。'
            elif field in ('WindowMenuButtonPosition', 'ColorButtonPosition'):
                note = '对应界面按钮在控件中的位置。'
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
                or (mod=='vsslssmod' and field=='Dependencies')):
                part='*'
            full = path+'.'+part if path else part
            if mod in ('foodshelves','purposefulstorage') and group=='transformations' and ':' in field and not isinstance(item,dict):
                continue
            if mod=='carryon' and field=='itemPoseGroups':
                rows[full] = '键为匹配的物品代码，值为该物品采用的持握姿态组名。'
                continue
            visit(item,full,part)

    visit(data,'','')
    missing=[key for key,value in rows.items() if not value]
    if strict and missing:
        raise ValueError(f'Missing packaged field help: {mod}/{filename} {missing}')
    return rows
