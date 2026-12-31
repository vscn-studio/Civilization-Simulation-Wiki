"""Summarize declared recipe fields; never invent defaults or runtime availability."""
import html, re

def safe(value):
    return html.escape(str(value),quote=False).replace('|','&#124;').replace('`','&#96;').replace('{{','&#123;&#123;').replace('\n','<br>')

def display_name(code,domain,langs,kind='item'):
    if not isinstance(code,str): return '未声明物品名称'
    dom,key=code.split(':',1) if ':' in code else (domain,code)
    for typ in [kind,'block' if kind=='item' else 'item']:
        value=langs.get((dom,typ+'-'+key)) or langs.get((dom,dom+':'+typ+'-'+key))
        if value and re.search('[\u4e00-\u9fff]',value): return re.sub('<[^>]*>','',value)
    return '变体材料（按代码匹配）' if '*' in code or '{' in code else '名称未汉化（见物品代码）'

def bed_disassembly(data, langs):
    """Combine the wood and metal variants only when every pair has the same yield per frame."""
    frames = {'bed': '普通单人', 'slattedbed': '板条单人', 'sturdybed': '加固单人',
              'doublebed': '普通双人', 'doubleslattedbed': '板条双人', 'doublesturdybed': '加固双人'}
    woods, metals, yields, variants = {}, {}, {}, set()
    for recipe in data:
        frame, saw = (recipe['ingredients'][k] for k in ('F', 'A'))
        attrs = frame['attributes']['types']
        wood, metal = attrs['wood'], attrs['metal']
        planks, nails = recipe['output'], frame['returnedStack']
        code = frame['code']
        counts = (planks['quantity'], nails['quantity'])
        if not (recipe.get('shapeless') and frame['quantity'] == 1 and '-bare-' in code
                and saw['tags'] == ['tool-saw'] and saw['toolDurabilityCost'] == 1
                and planks['code'] == 'game:plank-'+wood and nails['code'] == 'game:metalnailsandstrips-'+metal
                and yields.setdefault(code, counts) == counts):
            raise ValueError('Review the bed disassembly rules before grouping variants')
        woods[wood] = display_name(planks['code'], 'game', langs)
        metals[metal] = display_name(nails['code'], 'game', langs)
        variants.add((code, wood, metal))
    if len(variants) != len(data) or len(variants) != len(woods)*len(metals)*len(yields):
        raise ValueError('Incomplete or duplicate bed disassembly variants')

    out = [f'共 {len(data)} 种组合。把空床架与锯（<code>tool-saw</code>）放入制作格，位置不限。每次消耗 1 点锯耐久，木板与钉子组件保留原来的材质。', '',
           '| 床架 | 投入 1 件 | 返还木板 | 返还钉子组件 |', '| --- | --- | ---: | ---: |']
    for code, (planks, nails) in yields.items():
        name = frames[code.split(':')[1].split('-')[0]]
        out.append(f'| {name} | <code>{safe(code)}</code> | {planks} | {nails} |')
    for title, names in [('木板', woods), ('钉子组件', metals)]:
        labels = [safe(name) if not name.startswith('名称未汉化') else safe(code) for code, name in names.items()]
        out += ['', f'**{title}（{len(labels)} 种）**　'+'、'.join(labels)+'。']
    return out+['']


def recipe_summary(data,domain,langs):
    out=[]
    recipes=data if isinstance(data,list) else [data]
    for i,r in enumerate(recipes):
        if not isinstance(r,dict): continue
        out += [f'**方案 {i+1}**',''] if len(recipes)>1 else []
        ingredients=r.get('ingredients',{})
        rows=[]
        def collect(obj,label):
            if isinstance(obj,list):
                for j,v in enumerate(obj): collect(v,f'{label} {j+1}')
            elif isinstance(obj,dict):
                if 'code' in obj or obj.get('tags'):
                    if 'code' in obj:
                        code=obj['code']; name=display_name(code,domain,langs,obj.get('type','item'))
                    else:
                        tags = obj['tags']
                        code = ', '.join(tags) if isinstance(tags, list) else tags
                        name = {'tool-saw':'锯', 'tool-knife':'刀', 'tool-hammer':'锤', 'tool-chisel':'凿子',
                                'tool-axe':'斧头', 'tool-shears':'剪刀', 'tool-solderingiron':'烙铁',
                                'tool-trimming':'修剪工具', 'flux':'助熔剂', 'bark-fiber':'树皮纤维'}.get(code, '按标签匹配')
                    quantity=obj.get('quantity',obj.get('stacksize',obj.get('stackSize','未声明；按配方类型判定')))
                    if 'litres' in obj: quantity=f'{obj["litres"]} 升'
                    notes=[]
                    if obj.get('isTool'): notes.append('工具')
                    for k,cn in [('toolDurabilityCost','耐久消耗'),('consumeQuantity','实际消耗量'),('allowedVariants','允许变体'),('skipVariants','排除变体'),('minQuantity','最少数量'),('maxQuantity','最多数量')]:
                        if k in obj: notes.append(cn+'：'+str(obj[k]))
                    rows.append(f'| {safe(label)} | {safe(name)}<br><code>{safe(code)}</code> | {safe(quantity)} | {safe("；".join(notes) or "未声明附加限制")} |')
                else:
                    for k,v in obj.items():
                        if isinstance(v,(list,dict)): collect(v,f'{label} {k}')
        collect(ingredients,'投入')
        collect(r.get('output',{}),'产物')
        if rows:
            out += ['| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |','| --- | --- | --- | --- |',*rows,'']
        conditions=[]
        labels={'enabled':'配方开关','requiresTrait':'所需特性','sealHours':'密封时间（游戏小时）','cookingTime':'烹饪时间（原字段单位）','meltingPoint':'熔点','meltingDuration':'熔化时长（原字段单位）','width':'网格宽度','height':'网格高度','minTemp':'最低温度','maxTemp':'最高温度'}
        for key,cn in labels.items():
            if key in r: conditions.append(cn+'：'+safe(r[key]))
        if conditions: out += ['**加工条件：** '+'；'.join(conditions)+'。','']
        pattern=r.get('ingredientPattern')
        if isinstance(pattern,str):
            out += ['**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。','', '```text', pattern.replace(',','\n'),'```','']
        elif rows:
            out += ['**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。','']
        else:
            out += ['此配方采用特殊结构，尚未生成材料摘要；请展开原始定义核对，不能把缺失摘要当作无材料配方。','']
    return out
