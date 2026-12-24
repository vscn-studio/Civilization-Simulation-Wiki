<!-- generated:start -->
# 扩展材料

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Expanded Matter |
| 模组 ID | <code>em</code> |
| 模组版本 | 3.8.3 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0、原版生存 1.22.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

在手册里打开使用扩展材料的成品配方，点材料格查看可替换的变体，再为依赖它的工艺准备原料。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>dye_seal_hour_factor</code> | float | <code>62</code> | {"min": 2, "max": 240, "step": 2} | 植物染料密封所需时间，以小时为单位。默认值为 62。 |
| <code>flint_crushing_factor</code> | float | <code>1.5</code> | {"min": 1, "max": 3, "step": 0.25} | 一块燧石在粉碎机中能产出多少份粉碎的燧石 |
| <code>saltpeter_curing</code> | boolean | <code>false</code> | — | 是否可以使用稀释的硝石来保存食物？ |
| <code>ore_panning</code> | boolean | <code>true</code> | — | 是否应将某些稀有或无法通过常规方式获取的矿石（如铀）加入淘洗列表中？ |
| <code>flint_crushing</code> | boolean | <code>true</code> | — | 若启用，燧石矛和箭头可以在粉碎机中被粉碎 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/em/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/em/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/em)

[返回模组清单](/mods/)
<!-- generated:end -->
