<!-- generated:start -->
# 实操教学包

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Seraph Survival Guide Package |
| 模组 ID | <code>seraphguidepackage</code> |
| 模组版本 | 1.0.7 |
| 声明运行端 | 通用 |
| 声明依赖 | [新手引导](/mods/entries/seraphguide) 1.0.7 |
| 玩法分类 | 界面、汉化与客户端工具 |

## 使用教程 {#guide}

在相关物品或章节页点击「开始教程」，按右上角目标完成操作。主手、背包和准星目标会分别判定。[实操步骤](/guide/workshops)

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/seraphguidepackage/config/chapters.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/seraphguidepackage/config/chapters.json</code> | 定义生存指南章节及其包含的模组、手册页和配方。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].Id</code> | 该条目的唯一标识。 |
| <code>[].Mods</code> | 此章节关联的模组 ID 列表。 |
| <code>[].Pages</code> | 此章节包含的手册页面代码。 |
| <code>[].Recipes</code> | 此章节包含的配方代码。 |

</details>

<details><summary>assets/seraphguidepackage/config/recipe-domains.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/seraphguidepackage/config/recipe-domains.json</code> | 列出生存指南配方索引收录的资源域。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[]</code> | 配方索引中包含的模组 ID。 |

</details>

<details><summary>assets/seraphguidepackage/config/seraphguide/workshops.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/seraphguidepackage/config/seraphguide/workshops.json</code> | 定义手册制作演示及其步骤、材料、动作和结果。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].Chapter</code> | 该条目归属的手册章节 ID。 |
| <code>[].Mod</code> | 该条目所属的模组 ID。 |
| <code>[].Pages</code> | 此章节包含的手册页面代码。 |
| <code>[].Steps[].Action</code> | 判断本步是否完成的交互类型。 |
| <code>[].Steps[].Base</code> | 此步骤使用的基础物品代码。 |
| <code>[].Steps[].Count</code> | 完成当前步骤所需的数量。 |
| <code>[].Steps[].Layout</code> | 步骤展示使用的布局资源名称。 |
| <code>[].Steps[].Motion</code> | 步骤展示的制作动作类型。 |
| <code>[].Steps[].Part</code> | 此步骤使用的部件物品代码。 |
| <code>[].Steps[].Props</code> | 步骤展示中额外显示的属性。 |
| <code>[].Steps[].Result</code> | 此步骤展示的结果物品代码。 |
| <code>[].Steps[].Target</code> | 本步交互需要匹配的目标代码。 |
| <code>[].Steps[].Text</code> | 步骤说明文字或对应的翻译键。 |
| <code>[].Title</code> | 显示标题或对应的翻译键。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
