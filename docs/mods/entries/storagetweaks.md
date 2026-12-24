<!-- generated:start -->
# 储存调整

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Storage Tweaks |
| 模组 ID | <code>storagetweaks</code> |
| 模组版本 | 1.4.2 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体、原版生存 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

打开箱子后试用整理、合并和快速转存按钮。先给随身物品设好收藏，再进行批量整理或向附近容器卸货。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [storagetweaks-server.json](/reference/configs/0c0c6aafc551) | 服务端 | QuickStoreNearbySearchRadius 控制快速转存搜索半径。设置容器白名单或黑名单后在范围内放置测试容器。 |
| [storagetweaks.json](/reference/configs/9ac15e6226cf) | 客户端 | 用 HideSortButton 等开关设置容器按钮，并检查 SkipFavoritesWhenSorting 是否保留收藏物品。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>HideFavorites</code> | boolean | <code>false</code> | — | 隐藏收藏标记或收藏相关界面。 |
| <code>StackPerishables</code> | boolean | <code>false</code> | — | 整理时允许合并易腐物品。 |
| <code>SortHotbarWithBackpack</code> | boolean | <code>false</code> | — | 整理背包时也整理快捷栏。 |
| <code>HideSortButton</code> | boolean | <code>false</code> | — | 隐藏整理按钮。 |
| <code>HideStoreNearbyButton</code> | boolean | <code>false</code> | — | 隐藏向附近容器储存按钮。 |
| <code>HideStackPerishablesButton</code> | boolean | <code>false</code> | — | 隐藏合并易腐物品按钮。 |
| <code>HideQuickStoreButton</code> | boolean | <code>false</code> | — | 隐藏快速转存按钮。 |
| <code>SkipFavoritesWhenSorting</code> | boolean | <code>false</code> | — | 整理时跳过已收藏的物品。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/storagetweaks/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/storagetweaks/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
