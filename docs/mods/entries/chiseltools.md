<!-- generated:start -->
# 雕刻工具

| 项目 | 内容 |
| --- | --- |
| 模组名称 | chiseltools |
| 模组 ID | <code>chiseltools</code> |
| 模组版本 | 1.17.9 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 未列出 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

按 P 打开作品集，保存雕刻形状后可从作品集载入。用缩放仪复制时先瞄准样板，粘贴前确认目标位置有建造权限。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [qpchiseltoolserversettings.json](/reference/configs/4f98974e406d) | 服务端 | 用两条 qpchisel 工具消耗指令分别查看或修改手刨、缩放仪的耐久消耗，以同一种雕刻操作比较。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.pf</code> | 客户端 | 显示作品集命令提示。 | <code>.pf</code> |
| <code>.pf list &lt;匹配式&gt;</code> | 客户端 | 列出符合名称匹配式的作品文件，星号匹配全部。 | <code>.pf list *</code> |
| <code>.pf save &lt;文件名&gt;</code> | 客户端 | 把手持缩放仪复制的数据保存到指定文件。 | <code>.pf save workshop</code> |
| <code>.pf load &lt;文件名&gt;</code> | 客户端 | 把已保存的作品数据装回手持缩放仪。 | <code>.pf load workshop</code> |
| <code>.pf doorsound &lt;文件名&gt;</code> | 客户端，创造模式或 adddoorsound 权限 | 先瞄准方块输入 .pf doorsound list 查可用声音，再瞄准雕刻门，填入带资源域和 .ogg 后缀的声音路径。 | <code>.pf doorsound game:sounds/block/door.ogg</code> |
| <code>.pf doorsound list</code> | 客户端，创造模式或 adddoorsound 权限 | 选中一格方块后在聊天栏列出可用的非音乐 OGG 资源。 | <code>.pf doorsound list</code> |
| <code>.pf preview &lt;文件名&gt;</code> | 客户端 | 预览作品集文件。 | <code>.pf preview workshop</code> |
| <code>/qpchisel-handplaner-toolusage [倍率]</code> | controlserver | 省略参数查询手刨耐久消耗，传数值可调整。 | <code>/qpchisel-handplaner-toolusage 1</code> |
| <code>/qpchisel-pantograph-toolusage [倍率]</code> | controlserver | 查询或调整缩放仪耐久消耗。 | <code>/qpchisel-pantograph-toolusage 1</code> |
| <code>/qpchisel-resetdefaults</code> | controlserver | 恢复工具的服务端默认设置。 | <code>/qpchisel-resetdefaults</code> |

[配方与游戏内手册](/reference/recipes/chiseltools)

[返回模组清单](/mods/)
<!-- generated:end -->
