<!-- generated:start -->
# 手册改进

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Better Handbook |
| 模组 ID | <code>betterhandbook</code> |
| 模组版本 | 1.0.9 |
| 声明运行端 | 客户端 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 界面、汉化与客户端工具 |

## 使用教程 {#guide}

按 H 搜索物品，打开物品页查看用途和可制作它的配方。需要反复查看时使用书签。开启自动填充后，先打开背包并备齐原料，再点配方上的填充按钮。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [betterhandbook.json](/reference/configs/a630a4a23bdd) | 客户端 | 将 EnableBookmarks 设为 true，重启后按 H 打开条目并添加书签。EnableAutoFillButton 单独控制配方填充按钮。 |

个人书签由手册保存在 `ModConfig/betterhandbook-bookmarks.json`。增删书签请使用手册界面。

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>EnableHandbookPerformanceOptimizations</code> | boolean | <code>true</code> | — | 缓存和延迟手册筛选，加快重新打开和关闭行为，以及相关页面复用。当其他模组已接手手册性能补丁时请禁用此选项。 |
| <code>EnableCreatedByRecipeFilter</code> | boolean | <code>true</code> | — | 在合成手册页面构成时，将原版的“由...合成”扫描限制为可能匹配的网格配方。 |
| <code>EnableVariantGrouping</code> | boolean | <code>true</code> | — | 为重复的材料/地质变种显示一行手册条目，同时保留原始页面的可搜索性和可链接性。 |
| <code>EnableModCategoryTab</code> | boolean | <code>true</code> | — | 添加“模组”手册标签页以及按模组分组的物品/方块分类列表。 |
| <code>EnableBookmarks</code> | boolean | <code>true</code> | — | 添加书签存储、“书签”手册标签页以及书签详情页按钮。 |
| <code>EnableLockedPage</code> | boolean | <code>true</code> | — | 添加锁定页面详情按钮，并自动重新打开锁定的手册页面。 |
| <code>EnableAutoFillButton</code> | boolean | <code>true</code> | — | 为可合成物品添加手册“自动填充”按钮。 |
| <code>EnableUsesButton</code> | boolean | <code>true</code> | — | 添加手册“用途”按钮，从物品页面打开配方用途查询。 |
| <code>EnableUsesHotkey</code> | boolean | <code>true</code> | — | 注册 U 快捷键，用于从悬停物品打开配方用途查询。 |
| <code>EnableRecipeOverlays</code> | boolean | <code>true</code> | — | 显示配方辅助覆盖层、工具耐久度标记、最大堆叠信息以及自动填充失败的高亮提示。 |
| <code>EnableSlideshowScroll</code> | boolean | <code>true</code> | — | 允许使用鼠标滚轮控制手册物品和配方幻灯片的翻页。 |
| <code>EnableCraftingOutputConflictScroll</code> | boolean | <code>false</code> | — | 当多个配方匹配相同输入时，允许使用鼠标滚轮选择替代的合成网格输出。默认禁用，因为它会修补服务器端的合成行为。 |
| <code>EnableGenericContainerDropFix</code> | boolean | <code>true</code> | — | 对于没有存储类型的通用类型容器，跳过不安全的手册掉落预览。 |
| <code>ShowAutoFillMessages</code> | boolean | <code>false</code> | — | 当自动填充成功或失败时显示聊天消息。 |
| <code>EnableInfoLogging</code> | boolean | <code>false</code> | — | 记录一次性的BetterHandbook启动和索引摘要消息。 |
| <code>EnableDiagnosticLogging</code> | boolean | <code>false</code> | — | 记录详细的配方、按钮和自动填充诊断信息。此日志非常冗长。 |
| <code>EnableAutoFillTraceLogging</code> | boolean | <code>false</code> | — | 记录Shift+左键自动填充的每一步。仅在复现自动填充错误时启用。 |
| <code>EnableFailureLogging</code> | boolean | <code>true</code> | — | 记录可恢复的警告。错误始终会被记录。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/betterhandbook/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/betterhandbook/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
