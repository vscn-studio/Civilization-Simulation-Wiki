<!-- generated:start -->
# 闸门与吊桥

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Portcullis |
| 模组 ID | <code>portcullis</code> |
| 模组版本 | 1227.0.5 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

在手册里按用途查闸门、大门或吊桥，按目标宽度准备部件，预留升降或开合空间再试运行。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [portcullisconfig.json](/reference/configs/21d962966d2b) | 服务端 | 用测试闸门开关一次，确认动画和机关限制。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>PortcullisBurnDuration</code> | float | <code>30</code> | {"min": 30, "max": 300, "step": 0} | 每根木柴的燃烧时长，可设为 30 至 300（默认 30）。 |
| <code>PortcullisBurnDurationDisable</code> | boolean | <code>false</code> | — | 关闭燃烧时限，让火盆持续燃烧（默认 false）。 |
| <code>PortcullisSetBrazierEnable</code> | boolean | <code>true</code> | — | 启用火盆（默认 true）。 |
| <code>PortcullisSetTheRockEnable</code> | boolean | <code>true</code> | — | 启用藏剑石（默认 true）。 |
| <code>PortcullisSetDisplaycasesEnable</code> | boolean | <code>true</code> | — | 启用高脚展示柜（默认 true）。 |
| <code>PortcullisSetPortcllisEnable</code> | boolean | <code>true</code> | — | 启用升降闸门（默认 true）。 |
| <code>PortcullisSetDrawbridgeEnable</code> | boolean | <code>true</code> | — | 启用吊桥（默认 true）。 |
| <code>PortcullisSetLargeDoorEnable</code> | boolean | <code>true</code> | — | 启用大型门（默认 true）。 |
| <code>PortcullisSetSwitchEnable</code> | boolean | <code>true</code> | — | 启用开关和拉杆（默认 true）。 |
| <code>PortcullisSetTortureEnable</code> | boolean | <code>true</code> | — | 启用刑具（默认 true）。 |
| <code>PortcullisSetLampholderEnable</code> | boolean | <code>true</code> | — | 启用灯座（默认 true）。 |
| <code>PortcullisSwitchLevelOnlyEnable</code> | boolean | <code>false</code> | — | 禁止右键直接开合吊桥和升降闸门，须使用开关或拉杆。简易款除外（默认 false）。 |
| <code>PortcullisMechanismOnlyEnable</code> | boolean | <code>false</code> | — | 与 SetSwitchLevelOnlyEnable 同时设为 true 后，吊桥只能通过传动轴拉杆及相连的传动轴与齿轮机构开合。简易款除外（默认 false）。 |
| <code>PortcullisAnimationEnable</code> | boolean | <code>true</code> | — | 启用提灯动画（默认 true）。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/portcullis/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/portcullis/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/portcullis)

[返回模组清单](/mods/)
<!-- generated:end -->
