<!-- generated:start -->
# 野马

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Equus: Wild Horses 2.0 |
| 模组 ID | <code>equusferus</code> |
| 模组版本 | 1.0.6 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0、[遗传系统依赖库](/mods/entries/genelib) 3.1.2、[旅行与移动](/mods/entries/jaunt) 3.1.0 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

先找到并驯养野马。与 Jaunt 一起使用时在试骑中熟悉步态和耐力，再给成年马装配拉车或耕地用的装备。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>WorldGenSpawnRateFerus</code> | float | <code>1</code> | {"min": 0, "max": 100, "step": 0.1} | 生成新区块时野马的出现倍率。 |
| <code>RuntimeSpawnRateFerus</code> | float | <code>1</code> | {"min": 0, "max": 1000, "step": 0.1} | 运行中野马刷新的倍率。 |
| <code>saddlebreakCooldownWild</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.01} | 野马两次驯鞍尝试之间的冷却。 |
| <code>saddlebreaksWildAvg</code> | float | <code>15</code> | {"min": 1, "max": 50, "step": 0.5} | 完成驯鞍平均需要的尝试数。 |
| <code>saddlebreaksWildVar</code> | float | <code>2</code> | {"min": 0, "max": 10, "step": 0.5} | 野马驯鞍所需尝试数的随机波动。 |
| <code>pregnancydays_ferus</code> | float | <code>85</code> | {"min": 1, "max": 100, "step": 1} | 平均怀孕时长 |
| <code>pregnancycooldown_ferus</code> | float | <code>10</code> | {"min": 1, "max": 100, "step": 1} | 平均怀孕冷却时间 |
| <code>maxstamina_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.1} | 最大体力： |
| <code>staminaregen_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.1} | 体力恢复 |
| <code>swimstaminacost_ferus</code> | float | <code>0.1</code> | {"min": 0.01, "max": 1, "step": 0.01} | 游泳时 |
| <code>walkback_staminacost_ferus</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.001} | 后退行走 |
| <code>walk_staminacost_ferus</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.001} | 行走 |
| <code>trot_staminacost_ferus</code> | float | <code>0</code> | {"min": 0, "max": 1, "step": 0.001} | 快步 |
| <code>canter_staminacost_ferus</code> | float | <code>0.001</code> | {"min": 0, "max": 1, "step": 0.001} | 慢跑 |
| <code>gallop_staminacost_ferus</code> | float | <code>0.15</code> | {"min": 0, "max": 1, "step": 0.001} | 疾驰 |
| <code>idle_turnspeed_ferus</code> | float | <code>0.7</code> | {"min": 0.1, "max": 2, "step": 0.05} | 站立不动时的转向速度 |
| <code>tread_turnspeed_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.05} | 游泳待机时的转向速度 |
| <code>walkback_speed_ferus</code> | float | <code>0.01</code> | {"min": 0.001, "max": 0.1, "step": 0.005} | 移动速度 |
| <code>walkback_turnspeed_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>walk_speed_ferus</code> | float | <code>0.01</code> | {"min": 0.001, "max": 0.1, "step": 0.005} | 移动速度 |
| <code>walk_turnspeed_ferus</code> | float | <code>0.6</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>trot_speed_ferus</code> | float | <code>0.03</code> | {"min": 0.01, "max": 0.2, "step": 0.005} | 移动速度 |
| <code>trot_turnspeed_ferus</code> | float | <code>1.2</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>canter_speed_ferus</code> | float | <code>0.06</code> | {"min": 0.01, "max": 0.2, "step": 0.005} | 移动速度 |
| <code>canter_turnspeed_ferus</code> | float | <code>1.1</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>gallop_speed_ferus</code> | float | <code>0.115</code> | {"min": 0.01, "max": 0.2, "step": 0.005} | 移动速度 |
| <code>gallop_turnspeed_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>swim_speed_ferus</code> | float | <code>0.02</code> | {"min": 0.001, "max": 0.2, "step": 0.005} | 移动速度 |
| <code>swim_turnspeed_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>swimback_speed_ferus</code> | float | <code>0.01</code> | {"min": 0.001, "max": 0.1, "step": 0.005} | 移动速度 |
| <code>swimback_turnspeed_ferus</code> | float | <code>1</code> | {"min": 0.1, "max": 2, "step": 0.05} | 转向速度 |
| <code>disableswimback</code> | boolean | <code>false</code> | — | 禁用向后游泳 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/equusferus/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/equusferus/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/equusferus)

[返回模组清单](/mods/)
<!-- generated:end -->
