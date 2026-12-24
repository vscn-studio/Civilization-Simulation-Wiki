<!-- generated:start -->
# 马车与商队

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Cartwrights Caravan |
| 模组 ID | <code>cartwrightscaravan</code> |
| 模组版本 | 1.9.1 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

从手册选择宽车、窄车或雪橇并制作车体。先空车试推，再装货。配合文明补丁时，宽车和窄车还可挂到装有马辕的成年马。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>flutedurability</code> | float | <code>1</code> | {"min": 1, "max": 500, "step": 1} | 增加物质传送器（手推车召唤笛）的耐久度 |
| <code>cartfalldamage</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.1} | 摔落伤害 |
| <code>cartpitch</code> | boolean | <code>false</code> | — | 在斜坡上俯仰 |
| <code>cartdropContents</code> | boolean | <code>true</code> | — | 载具被摧毁时会掉落附件 |
| <code>cartstepheight</code> | float | <code>1.2</code> | {"min": 0.2, "max": 1.2, "step": 0.1} | 步高 |
| <code>cartstepupspeed</code> | float | <code>0.2</code> | {"min": 0.1, "max": 1, "step": 0.01} | 行走速度 |
| <code>cartcrateable</code> | boolean | <code>false</code> | — | 允许在手推车上放置板条箱（仅可用于使用 CarryOn 运输装满的板条箱） |
| <code>marketstallfalldamage</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.1} | 摔落伤害 |
| <code>marketstallpitch</code> | boolean | <code>false</code> | — | 在斜坡上俯仰 |
| <code>stalldropContents</code> | boolean | <code>true</code> | — | 载具被摧毁时会掉落附件 |
| <code>marketstallstepheight</code> | float | <code>1.2</code> | {"min": 0.2, "max": 1.2, "step": 0.1} | 步高 |
| <code>marketstallstepupspeed</code> | float | <code>0.2</code> | {"min": 0.1, "max": 1, "step": 0.01} | 行走速度 |
| <code>sledfalldamage</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.1} | 摔落伤害 |
| <code>sledpitch</code> | boolean | <code>false</code> | — | 在斜坡上俯仰 |
| <code>sleddropContents</code> | boolean | <code>true</code> | — | 载具被摧毁时会掉落附件 |
| <code>sledstepheight</code> | float | <code>1.2</code> | {"min": 0.2, "max": 1.2, "step": 0.1} | 步高 |
| <code>sledstepupspeed</code> | float | <code>0.2</code> | {"min": 0.1, "max": 1, "step": 0.01} | 行走速度 |
| <code>sledchestable</code> | boolean | <code>false</code> | — | 允许在雪橇上放置箱子和容器 |
| <code>basiccartwalkspeed</code> | float | <code>0.015</code> | {"min": 0.01, "max": 0.05, "step": 0.001} | 宽手推车 |
| <code>slimcartwalkspeed</code> | float | <code>0.016</code> | {"min": 0.01, "max": 0.05, "step": 0.001} | 窄手推车 |
| <code>marketstallwalkspeed</code> | float | <code>0.017</code> | {"min": 0.01, "max": 0.05, "step": 0.001} | 市场货摊和两轮斗车 |
| <code>sledwalkspeed</code> | float | <code>0.02</code> | {"min": 0.01, "max": 0.05, "step": 0.001} | 雪橇 |
| <code>basiccartjogspeed</code> | float | <code>0.03</code> | {"min": 0.01, "max": 0.1, "step": 0.001} | 宽手推车 |
| <code>slimcartjogspeed</code> | float | <code>0.033</code> | {"min": 0.01, "max": 0.1, "step": 0.001} | 窄手推车 |
| <code>marketstalljogspeed</code> | float | <code>0.034</code> | {"min": 0.01, "max": 0.1, "step": 0.001} | 市场货摊和两轮斗车 |
| <code>sledjogspeed</code> | float | <code>0.035</code> | {"min": 0.01, "max": 0.1, "step": 0.001} | 雪橇 |
| <code>basiccartsprintspeed</code> | float | <code>0.04</code> | {"min": 0.02, "max": 0.15, "step": 0.001} | 宽手推车 |
| <code>slimcartsprintspeed</code> | float | <code>0.045</code> | {"min": 0.02, "max": 0.15, "step": 0.001} | 窄手推车 |
| <code>marketstallsprintspeed</code> | float | <code>0.048</code> | {"min": 0.02, "max": 0.15, "step": 0.001} | 市场货摊和两轮斗车 |
| <code>sledsprintspeed</code> | float | <code>0.05</code> | {"min": 0.02, "max": 0.15, "step": 0.001} | 雪橇 |
| <code>basiccartwalkbackspeed</code> | float | <code>0.007</code> | {"min": 0.001, "max": 0.04, "step": 0.001} | 宽手推车 |
| <code>slimcartwalkbackspeed</code> | float | <code>0.008</code> | {"min": 0.001, "max": 0.04, "step": 0.001} | 窄手推车 |
| <code>marketstallwalkbackspeed</code> | float | <code>0.01</code> | {"min": 0.001, "max": 0.04, "step": 0.001} | 市场货摊和两轮斗车 |
| <code>sledwalkbackspeed</code> | float | <code>0.022</code> | {"min": 0.001, "max": 0.04, "step": 0.001} | 雪橇 |
| <code>cartswimspeed</code> | float | <code>0.02</code> | {"min": 0.001, "max": 0.05, "step": 0.001} | 宽和窄手推车 |
| <code>marketstallswimspeed</code> | float | <code>0.02</code> | {"min": 0.001, "max": 0.05, "step": 0.001} | 市场货摊和两轮斗车 |
| <code>sledswimspeed</code> | float | <code>0.02</code> | {"min": 0.001, "max": 0.05, "step": 0.001} | 雪橇 |
| <code>allowmarketstallsitting</code> | boolean | <code>false</code> | — | 允许坐在市场货摊上（目前第一人称动画存在问题） |
| <code>slimcartropetieable</code> | boolean | <code>false</code> | — | 窄手推车 |
| <code>widecartropetieable</code> | boolean | <code>false</code> | — | 宽手推车 |
| <code>marketstallropetieable</code> | boolean | <code>false</code> | — | 市场货摊和两轮斗车 |
| <code>sledropetieable</code> | boolean | <code>false</code> | — | 雪橇 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/cartwrightscaravan/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/cartwrightscaravan/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/cartwrightscaravan)

[返回模组清单](/mods/)
<!-- generated:end -->
