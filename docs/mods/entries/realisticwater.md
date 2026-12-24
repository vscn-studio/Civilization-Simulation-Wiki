<!-- generated:start -->
# 真实水流

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Realistic Water |
| 模组 ID | <code>realisticwater</code> |
| 模组版本 | 0.4.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0-rc.8 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

先在短水渠中引水，观察水的扩散和高差，再接入正式水路。创建世界时可在自定义选项中设定水流规则。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [RealisticWater-Server.json](/reference/configs/0c1359277855) | 服务端 | 在同样坡度下观察水流寻路与湖面扩展。 |

### 世界创建与世界设置

创建世界时在自定义选项中选择下列值。表中列出安装包声明的默认值，已有世界读取自己的设置。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>RWEnableRivulets</code> | bool | <code>true</code> | — | 启用细流。 |
| <code>RWEnableLakeExtension</code> | bool | <code>true</code> | — | 允许湖泊水体扩展。 |
| <code>RWFlowSearchDistance</code> | intrange | <code>20</code> | — | 查找水流去向的最大搜索距离。 |

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
