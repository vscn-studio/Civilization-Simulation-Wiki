<!-- generated:start -->
# 蓝图与投影

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Buildwright |
| 模组 ID | <code>buildwright</code> |
| 模组版本 | 1.0.11 |
| 声明运行端 | 客户端 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

按 B 打开工作台，框选两角后保存蓝图。载入后锁定投影、查看缺料，再逐块施工。用 `.bw close` 收起投影并保留选区。[蓝图流程](/guide/tools#blueprint)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [Buildwright.json](/reference/configs/e81fac76ed59) | 客户端 | 修改投影透明度后用B打开工作台，加载同一蓝图比较。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.bw workspace</code> | 客户端 | 打开工作台。 | <code>.bw workspace</code> |
| <code>.bw library</code> | 客户端 | 查看本地蓝图库。 | <code>.bw library</code> |
| <code>.bw list</code> | 客户端 | 列出本地蓝图。 | <code>.bw list</code> |
| <code>.bw corner1</code> | 客户端 | 指定第一个角及锚点。 | <code>.bw corner1</code> |
| <code>.bw corner2</code> | 客户端 | 指定第二个角。 | <code>.bw corner2</code> |
| <code>.bw status</code> | 客户端 | 查看选区或建造状态。 | <code>.bw status</code> |
| <code>.bw clear</code> | 客户端 | 取消选区，保留投影和世界方块。 | <code>.bw clear</code> |
| <code>.bw save &lt;名称&gt; [overwrite]</code> | 客户端 | 把选区保存为蓝图，追加 overwrite 会覆盖同名文件。 | <code>.bw save hut</code> |
| <code>.bw info &lt;名称&gt;</code> | 客户端 | 检查依赖和兼容性。 | <code>.bw info hut</code> |
| <code>.bw duplicate &lt;原名&gt; &lt;新名&gt;</code> | 客户端 | 复制本地蓝图。 | <code>.bw duplicate hut hut2</code> |
| <code>.bw template &lt;原名&gt; &lt;新名&gt;</code> | 客户端 | 生成可复用的模板副本。 | <code>.bw template hut wall</code> |
| <code>.bw load &lt;名称&gt; [匹配模式]</code> | 客户端 | 加载本地蓝图。 | <code>.bw load hut</code> |
| <code>.bw paste &lt;名称&gt; [匹配模式]</code> | 客户端 | 与 load 相同。 | <code>.bw paste hut</code> |
| <code>.bw place</code> | 客户端 | 切换锁定投影和跟随准星。 | <code>.bw place</code> |
| <code>.bw rotate [次数]</code> | 客户端 | 每次旋转四分之一圈。 | <code>.bw rotate 1</code> |
| <code>.bw move &lt;X&gt; &lt;Y&gt; &lt;Z&gt;</code> | 客户端 | 按三个坐标轴的格数移动投影。 | <code>.bw move 0 1 0</code> |
| <code>.bw move-relative &lt;前&gt; &lt;右&gt; &lt;上&gt;</code> | 客户端 | 按玩家朝向移动锁定的投影。 | <code>.bw move-relative 2 0 1</code> |
| <code>.bw display &lt;full&#124;missing&#124;wrong&#124;difference&gt;</code> | 客户端 | 切换完整、缺失、错误或全部差异显示。 | <code>.bw display missing</code> |
| <code>.bw clip &lt;轴&gt; &lt;最小&gt; &lt;最大&gt;</code> | 客户端 | 限制投影显示的局部坐标范围。 | <code>.bw clip y 0 3</code> |
| <code>.bw opacity &lt;数值&gt;</code> | 客户端 | 设置投影不透明度，范围 0.05 到 1。 | <code>.bw opacity 0.4</code> |
| <code>.bw mirror</code> | 客户端 | 切换投影镜像。 | <code>.bw mirror</code> |
| <code>.bw mode &lt;loose&#124;medium&#124;strict&gt;</code> | 客户端 | 选择宽松、中等或严格匹配。 | <code>.bw mode strict</code> |
| <code>.bw materials</code> | 客户端 | 查看所需材料与背包数量。 | <code>.bw materials</code> |
| <code>.bw materials-sort &lt;name&#124;required&#124;missing&#124;completed&gt;</code> | 客户端 | 选择材料清单排序方法。 | <code>.bw materials-sort missing</code> |
| <code>.bw materials-copy</code> | 客户端 | 把清单复制到剪贴板。 | <code>.bw materials-copy</code> |
| <code>.bw close</code> | 客户端 | 关闭投影或移动预览，保留选区。 | <code>.bw close</code> |
| <code>.bw cancel</code> | 客户端 | 取消选区并关闭投影。 | <code>.bw cancel</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
