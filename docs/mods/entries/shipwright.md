<!-- generated:start -->
# 造船

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Shipwright: Vessels of Distant Shores |
| 模组 ID | <code>shipwright</code> |
| 模组版本 | 1.5.1 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

按手册选择桨船或帆船，按船型备料并完成船体。下水后先在近岸试航，再装货并安排乘员。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>catboatSpeedMultiplier</code> | float | <code>2.5</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>catboatForwardAcceleration</code> | float | <code>0.08</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>catboatTurnSpeed</code> | float | <code>0.3</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>catboatTurnAcceleration</code> | float | <code>0.6</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>drakkarSpeedMultiplier</code> | float | <code>2.5</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>drakkarForwardAcceleration</code> | float | <code>0.02</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>drakkarTurnSpeed</code> | float | <code>0.2</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>drakkarTurnAcceleration</code> | float | <code>0.1</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>coracleSpeedMultiplier</code> | float | <code>1.3</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>coracleForwardAcceleration</code> | float | <code>0.4</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>coracleTurnSpeed</code> | float | <code>0.8</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>coracleTurnAcceleration</code> | float | <code>0.8</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>kayakSpeedMultiplier</code> | float | <code>1.8</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>kayakForwardAcceleration</code> | float | <code>0.5</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>kayakTurnSpeed</code> | float | <code>2</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>kayakTurnAcceleration</code> | float | <code>2</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>punterSpeedMultiplier</code> | float | <code>1.5</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>punterForwardAcceleration</code> | float | <code>0.2</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>punterTurnSpeed</code> | float | <code>1</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>punterTurnAcceleration</code> | float | <code>0.5</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>totoraSpeedMultiplier</code> | float | <code>1.6</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>totoraForwardAcceleration</code> | float | <code>0.5</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>totoraTurnSpeed</code> | float | <code>1</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>totoraTurnAcceleration</code> | float | <code>1</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>reedlongboatSpeedMultiplier</code> | float | <code>1.5</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>reedlongboatForwardAcceleration</code> | float | <code>0.2</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>reedlongboatTurnSpeed</code> | float | <code>1</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>reedlongboatTurnAcceleration</code> | float | <code>0.4</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>sailedreedboatSpeedMultiplier</code> | float | <code>1.2</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>sailedreedboatForwardAcceleration</code> | float | <code>0.05</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>sailedreedboatTurnSpeed</code> | float | <code>0.7</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>sailedreedboatTurnAcceleration</code> | float | <code>0.5</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>faeringSpeedMultiplier</code> | float | <code>2.5</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>faeringForwardAcceleration</code> | float | <code>0.07</code> | {"min": 0, "max": 1, "step": 0.01} | 加速度 |
| <code>faeringTurnSpeed</code> | float | <code>0.4</code> | {"min": 0, "max": 2, "step": 0.01} | 转向速度 |
| <code>faeringTurnAcceleration</code> | float | <code>0.5</code> | {"min": 0, "max": 2, "step": 0.01} | 转向灵活性 |
| <code>sailboatphysics</code> | boolean | <code>false</code> | — | 为原版帆船启用船匠物理 |
| <code>vanillaboatSpeedMultiplier</code> | float | <code>1.2</code> | {"min": 0, "max": 5, "step": 0.1} | 最高速度 |
| <code>vanillaboatForwardAcceleration</code> | float | <code>0.05</code> | {"min": 0, "max": 1, "step": 0.01} | 必须启用船匠帆船物理，此设置才会生效。 |
| <code>vanillaboatTurnSpeed</code> | float | <code>0.3</code> | {"min": 0, "max": 2, "step": 0.01} | 必须启用船匠帆船物理，此设置才会生效。 |
| <code>vanillaboatTurnAcceleration</code> | float | <code>0.4</code> | {"min": 0, "max": 2, "step": 0.01} | 必须启用船匠帆船物理，此设置才会生效。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/shipwright/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/shipwright/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/shipwright texturedebug on</code> | 玩家 | 开启帆面纹理调试采集。 | <code>/shipwright texturedebug on</code> |
| <code>/shipwright texturedebug off</code> | 玩家 | 停止帆面纹理调试采集。 | <code>/shipwright texturedebug off</code> |
| <code>/shipwright texturedebug dump</code> | 玩家 | 把已采集的帆面纹理数据写入 ModData/Shipwright。 | <code>/shipwright texturedebug dump</code> |

[配方与游戏内手册](/reference/recipes/shipwright)

[返回模组清单](/mods/)
<!-- generated:end -->
