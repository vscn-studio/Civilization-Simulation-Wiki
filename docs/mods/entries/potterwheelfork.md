<!-- generated:start -->
# 制陶轮

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Potter&#x27;s Wheel |
| 模组 ID | <code>potterwheelfork</code> |
| 模组版本 | 1227.0.8 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

持黏土按 Shift＋右键选配方，再持黏土右键塑形。空手 Shift＋右键取回黏土。从底部接入机械动力后仍需操作。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [potterwheelfork.json](/reference/configs/eecf9e6670f9) | 服务端 | 操作相同配方，分别核对手动与动力陶轮的进度。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>poweredMultiplier</code> | float | <code>2</code> | {"min": 0.5, "max": 4, "step": 0.1} | 接入机械动力后的速度倍率（默认 2.0）。数值过高可能导致塑形异常，建议将 voxelsPerUse 保持在约 20 以下。 |
| <code>voxelsPerUse</code> | integer | <code>1</code> | {"min": 1, "max": 20} | 每个游戏刻填充的黏土体素数（默认 1）。 |
| <code>hideMultiOutputRecipes</code> | boolean | <code>false</code> | — | 设为 true 时隐藏会产出多个物品的陶轮配方，以限制为单件产出。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/potterwheelfork/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/potterwheelfork/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/potterwheelfork)

[返回模组清单](/mods/)
<!-- generated:end -->
