<!-- generated:start -->
# 实体表面行走

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Walkable Entities |
| 模组 ID | <code>walkableentities</code> |
| 模组版本 | 1.0.52 |
| 声明运行端 | 通用 |
| 声明依赖 | 未列出 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

登上受支持的船只或列车平台，先在甲板上缓慢移动，检查平台边缘与行走范围，再启动载具。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [WalkableEntitiesConfig.json](/reference/configs/18b33f1d46e7) | 服务端 | AllowUnseatedSailing、AllowAnimalTransport 分别控制离座航行和动物运输。Vehicles 下按船型选择对应平台。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/walkableentities/config/platforms/airships-tier1.json 等 7 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/walkableentities/config/platforms/airships-tier1.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/airships-tier2.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/barkcanoe.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/faering.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/joyofsailing.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/vanilla-raft-bamboo.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/vanilla-raft.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>attachmentBoxes</code> | 按模型挂点定义独立的局部碰撞盒。 |
| <code>authorEditedAfterCompaction</code> | 记录整理模型后是否人工编辑。 |
| <code>boxes</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>boxes[]</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>collisionModelRevision</code> | 碰撞模型的修订号。 |
| <code>editedCollisionModel</code> | 指定采用修订后的碰撞模型。 |
| <code>entityPrefix</code> | 匹配实体代码的前缀。 |
| <code>requiredClass</code> | 要求载具实现的实体类。 |
| <code>schemaVersion</code> | 文件结构版本。 |
| <code>sourceShape</code> | 提供原始造型的模型资源。 |

</details>

<details><summary>assets/walkableentities/config/platforms/catboat.json 等 10 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/walkableentities/config/platforms/catboat.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/coracle.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/drakkar.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/kayak.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/largejunker.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/punter.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/reedlongboat.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/sailedreedboat.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/totora.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/vanilla-sailed.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>attachmentBoxes</code> | 按模型挂点定义独立的局部碰撞盒。 |
| <code>authorEditedAfterCompaction</code> | 记录整理模型后是否人工编辑。 |
| <code>boxes</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>boxes[]</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>collisionModelRevision</code> | 碰撞模型的修订号。 |
| <code>editedCollisionModel</code> | 指定采用修订后的碰撞模型。 |
| <code>entityPrefix</code> | 匹配实体代码的前缀。 |
| <code>schemaVersion</code> | 文件结构版本。 |
| <code>sourceShape</code> | 提供原始造型的模型资源。 |

</details>

<details><summary>assets/walkableentities/config/platforms/seaworthy.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/walkableentities/config/platforms/seaworthy.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>attachmentBoxes</code> | 按模型挂点定义独立的局部碰撞盒。 |
| <code>boxes</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>boxes[]</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>entityCodes</code> | 适用的实体代码列表。 |
| <code>schemaVersion</code> | 文件结构版本。 |
| <code>sourceShape</code> | 提供原始造型的模型资源。 |

</details>

<details><summary>assets/walkableentities/config/platforms/traderboat.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/walkableentities/config/platforms/traderboat.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>attachmentBoxes</code> | 按模型挂点定义独立的局部碰撞盒。 |
| <code>authorEditedAfterCompaction</code> | 记录整理模型后是否人工编辑。 |
| <code>boxes</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>boxes[]</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>collisionModelRevision</code> | 碰撞模型的修订号。 |
| <code>dryInteriorBoxes</code> | 船内保持干燥的区域。 |
| <code>dryInteriorBoxes[]</code> | 船内保持干燥的区域。 |
| <code>editedCollisionModel</code> | 指定采用修订后的碰撞模型。 |
| <code>entityPrefix</code> | 匹配实体代码的前缀。 |
| <code>requiredClass</code> | 要求载具实现的实体类。 |
| <code>schemaVersion</code> | 文件结构版本。 |
| <code>sourceShape</code> | 提供原始造型的模型资源。 |

</details>

<details><summary>assets/walkableentities/config/platforms/yang-minecart-engine-primitive.json 等 13 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/walkableentities/config/platforms/yang-minecart-engine-primitive.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-minecart-engine-simple.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-minecart-engine-standard.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-minecart-flatbed.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-locomotive-advanced.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-locomotive-primitive.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-locomotive-simple.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-locomotive-standard.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-wagon-boxcar.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-wagon-early-boxcar.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-wagon-early-passenger.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-wagon-fridge.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |
| <code>assets/walkableentities/config/platforms/yang-sg-wagon-passenger.json</code> | 为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>attachmentBoxes</code> | 按模型挂点定义独立的局部碰撞盒。 |
| <code>boxes</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>boxes[]</code> | 平台的碰撞盒，对角点依次填入两组 XYZ 坐标。 |
| <code>editedCollisionModel</code> | 指定采用修订后的碰撞模型。 |
| <code>entityPrefix</code> | 匹配实体代码的前缀。 |
| <code>requiredClass</code> | 要求载具实现的实体类。 |
| <code>schemaVersion</code> | 文件结构版本。 |
| <code>sourceShape</code> | 提供原始造型的模型资源。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.wecollisions</code> | 客户端 | 切换最近载具平台的碰撞盒显示。 | <code>.wecollisions</code> |
| <code>.weholddebug</code> | 客户端 | 切换商船货舱诊断，采集 20 秒。 | <code>.weholddebug</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
