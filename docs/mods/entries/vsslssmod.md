<!-- generated:start -->
# 生存模拟

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Seraph A Living Survival Simulation |
| 模组 ID | <code>vsslssmod</code> |
| 模组版本 | 1.0.44 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 三个核心模组 |

## 使用教程 {#guide}

按 C 查水量和体温，按 H 查手册。靠近水源按住 Shift＋右键饮水，按住 P 按压止血。站稳按 K 躺下，坐下后按 K 则短休。[睡眠与恢复](/guide/survival#sleep)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [vsslssmod.Server.json](/reference/configs/9ed44761146e) | 服务端 | 停止服务端，保留 Format 与 ConfigVersion，编辑所需分组后重启。先 /vsslssmod check 查看自身，再由管理员 /vsslssmod probe 检查快照。 |
| <code>vsslssmod.Foods.json</code>（本实例未生成） | 服务端 | 可选覆盖。以包内 assets/vsslssmod/config/foods.json 为模板，保留完整结构，调整 Foods 中对应代码的份量和每百克组成，重启后查看食物手册。 |

### vsslssmod.Foods.json

| 字段 | 默认值或计量基准 | 作用 |
| --- | --- | --- |
| <code>Format</code> | seraph.release.foods | 食物目录格式标识。 |
| <code>Version</code> | 1 | 目录结构版本。 |
| <code>Foods</code> | 逐项食材 | 优先匹配具体代码或模式，每条记录定义一份食物的剂量和组成。 |
| <code>CategoryBaselines</code> | 按类别 | 没有专属条目时供允许回退的食材使用。 |
| <code>Exclusions</code> | 按代码 | 列出禁用营养回退的物品及其原因。 |
| <code>ReviewedFallbacks</code> | {} | 记录已审核的额外回退匹配项。 |
| <code>DataSource</code> | 随模板保留 | 记录数据集、计量基准、每日参考量及加工假设。 |
| <code>Foods[].Codes</code> | 按条目 | 匹配物品代码或模式。 |
| <code>Foods[].PortionG</code> | 克 | 每份的可食质量。 |
| <code>Foods[].PortionMethod</code> | 按条目 | 决定使用显式克数还是按饱食能量换算份量。 |
| <code>Foods[].Density</code> | 按条目 | 将液体体积换算为质量时使用的密度。 |
| <code>Foods[].WaterGPer100G</code> | 克／100 克 | 食材的水分。 |
| <code>Foods[].EnergyKJPer100G</code> | 千焦／100 克 | 可利用能量。 |
| <code>Foods[].AlcoholGPer100G</code> | 克／100 克 | 食物带入的酒精。 |
| <code>Foods[].SodiumMgPer100G</code> | 毫克／100 克 | 钠含量。 |
| <code>Foods[].PotassiumMgPer100G</code> | 毫克／100 克 | 钾含量。 |
| <code>Foods[].Per100G</code> | 克／100 克 | carbohydrate、protein、fat、fiber 分别记录可利用碳水、蛋白质、脂肪和纤维。 |
| <code>Foods[].MicroPer100G</code> | 按键标明的毫克或微克／100 克 | 填写钙、铁、锌、维生素 A、C、B1、B6、叶酸和 B12 的含量。 |
| <code>Foods[].MicroReserveScale</code> | 按条目 | 校准微量素进入身体储备时的倍率。 |
| <code>Foods[].CookedReference</code> | 按条目 | 指定熟制所参照的食材数据。 |
| <code>Foods[].CookedQuantityScale</code> | 按条目 | 调整熟制时的数量换算。 |
| <code>Foods[].Preparation</code> | 按条目 | 记录生、熟等加工状态。 |
| <code>Foods[].Coverage</code> | 按条目 | 标记具体校准或类别回退的覆盖情况。 |
| <code>Foods[].Confidence</code> | 按条目 | 标记数据把握程度。 |
| <code>Foods[].Source</code> | 按条目 | 记录组成数据依据。 |
| <code>Foods[].PortionBasis</code> | 按条目 | 记录每份重量的推算依据。 |

食品与类别基准共用[包内模板的逐字段单位](#food-template-fields)。从完整模板开始修改，并用[食物校准表](/develop/food-calibration)核对数值。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vsslssmod/config/compatibility.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vsslssmod/config/compatibility.json</code> | 记录本版识别的外部模组、版本、能力归属及配套处理。用 /vsslssmod compat 查看实际加载结果。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].Acceptance</code> | 记录本版本兼容验收条件。 |
| <code>[].CapabilityOwner</code> | 为每项能力指定负责处理的模组。 |
| <code>[].Description</code> | 控件帮助文字或翻译键。 |
| <code>[].File</code> | 识别兼容记录所指的模组包。 |
| <code>[].IntegrationDomains</code> | 列出涉及的集成领域。 |
| <code>[].ModId</code> | 外部模组的标识。 |
| <code>[].Name</code> | 外部模组的名称。 |
| <code>[].Policy</code> | 声明该项兼容的处理策略。 |
| <code>[].Scope</code> | 说明兼容覆盖的功能范围。 |
| <code>[].SeraphHandling</code> | 描述生存模拟如何接管或协调此能力。 |
| <code>[].Status</code> | 记录该兼容项的支持状态。 |
| <code>[].Version</code> | 目录结构版本。 |

</details>

<details><summary id="food-template-fields">assets/vsslssmod/config/foods.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vsslssmod/config/foods.json</code> | 定义食材匹配规则、每份重量和每百克组成。覆盖文件及逐项用途见本页的 vsslssmod.Foods.json。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>CategoryBaselines</code> | 没有专属条目时供允许回退的食材使用。 |
| <code>CategoryBaselines.*</code> | 按 Fruit（水果）、Vegetable（蔬菜）、Grain（谷物）、Protein（蛋白质类）或 Dairy（乳制品）提供该类食物的基准。 |
| <code>CategoryBaselines.*.Codes</code> | 匹配物品代码或模式。 |
| <code>CategoryBaselines.*.Confidence</code> | 标记数据把握程度。 |
| <code>CategoryBaselines.*.Coverage</code> | 标记具体校准或类别回退的覆盖情况。 |
| <code>CategoryBaselines.*.Density</code> | 将液体体积换算为质量时使用的密度。 |
| <code>CategoryBaselines.*.EnergyKJPer100G</code> | 可利用能量。 |
| <code>CategoryBaselines.*.MicroPer100G</code> | 填写钙、铁、锌、维生素 A、C、B1、B6、叶酸和 B12 的含量。 |
| <code>CategoryBaselines.*.Per100G</code> | carbohydrate、protein、fat、fiber 分别记录可利用碳水、蛋白质、脂肪和纤维。 |
| <code>CategoryBaselines.*.Per100G.carbohydrate</code> | 每 100 克可食部分所含的可利用碳水化合物，单位为克。 |
| <code>CategoryBaselines.*.Per100G.fat</code> | 每 100 克可食部分所含的脂肪，单位为克。 |
| <code>CategoryBaselines.*.Per100G.fiber</code> | 每 100 克可食部分所含的膳食纤维，单位为克。 |
| <code>CategoryBaselines.*.Per100G.protein</code> | 每 100 克可食部分所含的蛋白质，单位为克。 |
| <code>CategoryBaselines.*.PortionBasis</code> | 记录每份重量的推算依据。 |
| <code>CategoryBaselines.*.PortionG</code> | 每份的可食质量。 |
| <code>CategoryBaselines.*.PortionMethod</code> | 决定使用显式克数还是按饱食能量换算份量。 |
| <code>CategoryBaselines.*.PotassiumMgPer100G</code> | 钾含量。 |
| <code>CategoryBaselines.*.Preparation</code> | 记录生、熟等加工状态。 |
| <code>CategoryBaselines.*.SodiumMgPer100G</code> | 钠含量。 |
| <code>CategoryBaselines.*.WaterGPer100G</code> | 食材的水分。 |
| <code>DataSource</code> | 记录数据集、计量基准、每日参考量及加工假设。 |
| <code>DataSource.Basis</code> | 说明营养成分采用的计量基准。 |
| <code>DataSource.Completeness</code> | 记录本目录的营养覆盖范围和缺项处理。 |
| <code>DataSource.DailyReferences</code> | 记录估算每日参考摄入量时所用的基准。 |
| <code>DataSource.Dataset</code> | 记录这套食物成分采用的数据集名称。 |
| <code>DataSource.Energy</code> | 说明能量数据的单位和换算方法。 |
| <code>DataSource.MicroUnits</code> | 记录微量营养素分别使用的单位。 |
| <code>DataSource.Processing</code> | 说明数据在烹饪和加工时作何处理。 |
| <code>Exclusions</code> | 列出禁用营养回退的物品及其原因。 |
| <code>Exclusions.*</code> | 键为排除的物品代码或匹配式，值为排除原因。命中时跳过营养回退。 |
| <code>Foods</code> | 优先匹配具体代码或模式，每条记录定义一份食物的剂量和组成。 |
| <code>Foods[].AlcoholGPer100G</code> | 食物带入的酒精。 |
| <code>Foods[].Codes</code> | 匹配物品代码或模式。 |
| <code>Foods[].Confidence</code> | 标记数据把握程度。 |
| <code>Foods[].CookedQuantityScale</code> | 调整熟制时的数量换算。 |
| <code>Foods[].CookedReference</code> | 指定熟制所参照的食材数据。 |
| <code>Foods[].Coverage</code> | 标记具体校准或类别回退的覆盖情况。 |
| <code>Foods[].Density</code> | 将液体体积换算为质量时使用的密度。 |
| <code>Foods[].EnergyKJPer100G</code> | 可利用能量。 |
| <code>Foods[].MicroPer100G</code> | 填写钙、铁、锌、维生素 A、C、B1、B6、叶酸和 B12 的含量。 |
| <code>Foods[].MicroPer100G.b12Ug</code> | 每 100 克可食部分的维生素 B12，单位为微克。 |
| <code>Foods[].MicroPer100G.b1Mg</code> | 每 100 克可食部分的维生素 B1，单位为毫克。 |
| <code>Foods[].MicroPer100G.b6Mg</code> | 每 100 克可食部分的维生素 B6，单位为毫克。 |
| <code>Foods[].MicroPer100G.calciumMg</code> | 每 100 克可食部分所含的钙，单位为毫克。 |
| <code>Foods[].MicroPer100G.folateUgDFE</code> | 每 100 克可食部分的叶酸，单位为微克膳食叶酸当量（DFE）。 |
| <code>Foods[].MicroPer100G.ironMg</code> | 每 100 克可食部分所含的铁，单位为毫克。 |
| <code>Foods[].MicroPer100G.vitaminAUgRAE</code> | 每 100 克可食部分的维生素 A，单位为微克视黄醇活性当量（RAE）。 |
| <code>Foods[].MicroPer100G.vitaminCMg</code> | 每 100 克可食部分的维生素 C，单位为毫克。 |
| <code>Foods[].MicroPer100G.zincMg</code> | 每 100 克可食部分所含的锌，单位为毫克。 |
| <code>Foods[].MicroReserveScale</code> | 校准微量素进入身体储备时的倍率。 |
| <code>Foods[].MicroReserveScale.ironMg</code> | 铁从这份食物进入角色储备时使用的倍率，1 表示按原值计入。 |
| <code>Foods[].Per100G</code> | carbohydrate、protein、fat、fiber 分别记录可利用碳水、蛋白质、脂肪和纤维。 |
| <code>Foods[].Per100G.carbohydrate</code> | 每 100 克可食部分所含的可利用碳水化合物，单位为克。 |
| <code>Foods[].Per100G.fat</code> | 每 100 克可食部分所含的脂肪，单位为克。 |
| <code>Foods[].Per100G.fiber</code> | 每 100 克可食部分所含的膳食纤维，单位为克。 |
| <code>Foods[].Per100G.protein</code> | 每 100 克可食部分所含的蛋白质，单位为克。 |
| <code>Foods[].PortionBasis</code> | 记录每份重量的推算依据。 |
| <code>Foods[].PortionG</code> | 每份的可食质量。 |
| <code>Foods[].PortionMethod</code> | 决定使用显式克数还是按饱食能量换算份量。 |
| <code>Foods[].PotassiumMgPer100G</code> | 钾含量。 |
| <code>Foods[].Preparation</code> | 记录生、熟等加工状态。 |
| <code>Foods[].SodiumMgPer100G</code> | 钠含量。 |
| <code>Foods[].WaterGPer100G</code> | 食材的水分。 |
| <code>Format</code> | 食物目录格式标识。 |
| <code>ReviewedFallbacks</code> | 记录已审核的额外回退匹配项。 |
| <code>Version</code> | 目录结构版本。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/vsslssmod</code> | 玩家 | 查看运行模式、会话数和版本。 | <code>/vsslssmod</code> |
| <code>/vsslssmod check</code> | 玩家 | 查看本人状态和行动限制。 | <code>/vsslssmod check</code> |
| <code>/vsslssmod drink</code> | 玩家 | 检查当前饮水交互，须有服务端刚收到的持续饮水输入。实际操作为对水源按住 Shift＋右键。 | <code>/vsslssmod drink</code> |
| <code>/vsslssmod pressure</code> | 玩家 | 显示按压止血的操作提示。站定后按住 P，直到出血减缓或动作结束。 | <code>/vsslssmod pressure</code> |
| <code>/vsslssmod clean</code> | 玩家 | 显示清洗提示。空手对地上放置的水桶按住 Shift＋右键。在水中或对准装水的开放木桶时，只按 Shift 并保持静止。 | <code>/vsslssmod clean</code> |
| <code>/vsslssmod cancel</code> | 玩家 | 取消本人的护理动作。 | <code>/vsslssmod cancel</code> |
| <code>/vsslssmod mode &lt;survival&#124;shadow&#124;observe&gt;</code> | controlserver | 切换应用生理效果、仅模拟或观察模式。 | <code>/vsslssmod mode survival</code> |
| <code>/vsslssmod compat</code> | controlserver | 列出能力、提供者和当前负责模组。 | <code>/vsslssmod compat</code> |
| <code>/vsslssmod probe</code> | controlserver，游戏内玩家 | 强制采集本人诊断快照。 | <code>/vsslssmod probe</code> |
| <code>/vsslssmod dreamsample</code> | controlserver，玩家 | 清醒时立即请求采集自己的梦境画面，完成后重新计算自动采样间隔。 | <code>/vsslssmod dreamsample</code> |
| <code>/vsslssmod speed &lt;倍率&gt;</code> | controlserver | 显示日历调速提示。测试游戏日历速度使用原版 /time speed。 | <code>/vsslssmod speed 1</code> |
| <code>.vsslssmodhud</code> | 客户端 | 切换人体部位图。 | <code>.vsslssmodhud</code> |
| <code>.slssdebug</code> | 客户端 | 切换活动调试显示。 | <code>.slssdebug</code> |
| <code>.slsspollution</code> | 客户端 | 切换污染范围高亮。 | <code>.slsspollution</code> |
| <code>.slssperf start</code> | 客户端 | 开始本机生存模拟性能采样。 | <code>.slssperf start</code> |
| <code>.slssperf stop</code> | 客户端 | 停止本次性能采样。 | <code>.slssperf stop</code> |
| <code>.slssperf status</code> | 客户端 | 查看采样是否进行及进度。 | <code>.slssperf status</code> |
| <code>.slssperf</code> | 客户端 | 开始采样，效果同 .slssperf start。 | <code>.slssperf</code> |

## 相关教程

[玩家入门](/guide/start) · [生存系统](/guide/survival) · [开发者 API](/develop/api)

[配方与游戏内手册](/reference/recipes/vsslssmod)

[返回模组清单](/mods/)
<!-- generated:end -->
