# 兼容性与排障

## 先看能力所有权

运行 `/vsslssmod compat`，确认每项 capability 只有一个 owner。重复 owner 会造成双重饮水、重复伤口或环境计量。

## 常见排查

| 现象 | 检查 |
| --- | --- |
| 起名时看到黑色背景 | 先看底部对话框。用空格显示整句，或跳过介绍在右上角[起名](/guide/civilization#naming) |
| 新角色打不开箱子 | 看右上角是否仍有[新手保护倒计时](/guide/start#protection)，保护期内限制储物容器交互 |
| N 键同时触发两个功能 | 给[领地科技树](/guide/technology)和[语音发言](/guide/tools#voice)设置不同的按键 |
| 已建成设施没有记录科技 | 确认设施本身在领地内且玩家有建造权。组合目标需要在同一领地完成全部子项 |
| 多锅烹饪只看到一份配料 | 将鼠标移到对应锅的食材行，再查[烹饪助手](/mods/entries/cookui#settings) |
| 铺好床仍不能睡 | 检查[床褥四角](/pack/camp#beds)是否全部固定，以及床位占用、浸水和领地权限 |
| 纸图不显示坐标或航点 | 输入 `.imma` 检查导航，手持有固定标记的地图并靠近目标。本实例允许导航，隐藏坐标。见[纸图设置](/mods/entries/immersivemapsapi#settings) |
| 穿戴时衣服和护甲闪烁 | 确认[服装与盔甲闪烁修复](/mods/entries/clothingzfightfix)已加载，切到第三人称逐件检查 |
| C 键长时间显示同步中 | 服务端快照未刷新、协议版本不匹配或模组未加载 |
| 找不到熟蔬菜的营养或酒精绷带的配方 | 当前安装包有[两份资源文件结尾不完整](/reference/recipes/#安装包中未能读取的条目)。本站未从这两份文件收录数值和配方，请在游戏中按 H 核对。 |
| 食物不增加营养 | 代码未出现在校准表，查看 `UnmappedPortions` |
| 水被判定污染 | 查看水源种类、过滤阶段和 `WaterBatch` 病原/危害字段 |
| 伤口没有护理效果 | 检查治疗路由、`RequiresWound`、伤口类型和 receipt |
| 配置无法加载 | 检查 `Format=seraph.release.config`、`ConfigVersion=1` 及嵌套 Validate |

保留服务器日志中的错误文本和 capability 输出，第三方 DLL 的类型存在本身不能证明运行时一定启用。
