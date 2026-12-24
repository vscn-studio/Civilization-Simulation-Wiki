<!-- generated:start -->
# 摄影与回放

| 项目 | 内容 |
| --- | --- |
| 模组名称 | VS Director |
| 模组 ID | <code>vsdirector</code> |
| 模组版本 | 1.0.4-pre.10 |
| 声明运行端 | 通用 |
| 声明依赖 | [图形界面库](/mods/entries/vsimgui) 1.2.7、游戏本体 1.22.3 |
| 玩法分类 | 交易、社交与创作 |

## 使用教程 {#guide}

按 F9 打开工作区，先保存两个机位，再为路径设置不同时间的关键帧并预览。录制前检查音轨和输出目录。[机位与回放](/guide/tools#director)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [VSDirector.json](/reference/configs/93be944b69fa) | 客户端 | 按F9打开面板，录制短片并核对帧率、音轨和回放。 |
| [VSDirectorServer.json](/reference/configs/e5b0b4ec8897) | 服务端 | 在测试服授权后，用远处机位检查区块加载范围与超时释放。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.director panel</code> | 客户端，联机受服务器权限限制 | 打开导演面板。 | <code>.director panel</code> |
| <code>.director status</code> | 客户端，联机受服务器权限限制 | 检查导演工具状态。 | <code>.director status</code> |
| <code>.director add &lt;名称&gt;</code> | 客户端，联机受服务器权限限制 | 按当前位置添加机位。 | <code>.director add hill</code> |
| <code>.director list</code> | 客户端，联机受服务器权限限制 | 列出机位。 | <code>.director list</code> |
| <code>.director view &lt;机位&gt;</code> | 客户端，联机受服务器权限限制 | 切换到指定机位。 | <code>.director view hill</code> |
| <code>.director update &lt;机位&gt;</code> | 客户端，联机受服务器权限限制 | 用当前位置更新机位。 | <code>.director update hill</code> |
| <code>.director exit</code> | 客户端，联机受服务器权限限制 | 退出机位视角。 | <code>.director exit</code> |
| <code>.director path panel</code> | 客户端，联机受服务器权限限制 | 打开路径面板。 | <code>.director path panel</code> |
| <code>.director path list</code> | 客户端，联机受服务器权限限制 | 列出路径。 | <code>.director path list</code> |
| <code>.director path create &lt;名称&gt;</code> | 客户端，联机受服务器权限限制 | 新建路径。 | <code>.director path create town</code> |
| <code>.director path key &lt;路径&gt; &lt;秒&gt;</code> | 客户端，联机受服务器权限限制 | 把当前镜头记录到指定时刻。 | <code>.director path key town 0</code> |
| <code>.director path unkey &lt;路径&gt; &lt;序号&gt;</code> | 客户端，联机受服务器权限限制 | 移除指定关键帧，从 1 开始计数。 | <code>.director path unkey town 2</code> |
| <code>.director path play &lt;路径&gt;</code> | 客户端，联机受服务器权限限制 | 正向播放路径。 | <code>.director path play town</code> |
| <code>.director path reverse &lt;路径&gt;</code> | 客户端，联机受服务器权限限制 | 反向播放路径。 | <code>.director path reverse town</code> |
| <code>.director path loop &lt;路径&gt; &lt;once&#124;loop&#124;pingpong&gt;</code> | 客户端，联机受服务器权限限制 | 设置单次、循环或往返播放。 | <code>.director path loop town once</code> |
| <code>.director path preview &lt;路径&gt; &lt;on&#124;off&gt;</code> | 客户端，联机受服务器权限限制 | 切换路径预览。 | <code>.director path preview town on</code> |
| <code>.director path speed &lt;路径&gt; &lt;倍率&gt;</code> | 客户端，联机受服务器权限限制 | 调整路径播放速度。 | <code>.director path speed town 0.5</code> |
| <code>.director path stop</code> | 客户端，联机受服务器权限限制 | 停止播放路径。 | <code>.director path stop</code> |
| <code>.director follow panel</code> | 客户端，联机受服务器权限限制 | 打开跟拍面板。 | <code>.director follow panel</code> |
| <code>.director follow list</code> | 客户端，联机受服务器权限限制 | 列出跟拍机位。 | <code>.director follow list</code> |
| <code>.director follow play &lt;名称&gt;</code> | 客户端，联机受服务器权限限制 | 启动指定跟拍。 | <code>.director follow play walk</code> |
| <code>.director follow stop</code> | 客户端，联机受服务器权限限制 | 停止跟拍。 | <code>.director follow stop</code> |
| <code>.director replay panel</code> | 客户端，联机受服务器权限限制 | 打开回放面板。 | <code>.director replay panel</code> |
| <code>.director replay record &lt;名称&gt;</code> | 客户端，联机受服务器权限限制 | 开始录制回放。 | <code>.director replay record harvest</code> |
| <code>.director replay stop</code> | 客户端，联机受服务器权限限制 | 停止当前回放操作。 | <code>.director replay stop</code> |
| <code>.director replay list</code> | 客户端，联机受服务器权限限制 | 列出回放。 | <code>.director replay list</code> |
| <code>.director replay play &lt;名称&gt;</code> | 客户端，联机受服务器权限限制 | 播放已保存的回放。 | <code>.director replay play harvest</code> |
| <code>.director replay pause</code> | 客户端，联机受服务器权限限制 | 切换暂停状态。 | <code>.director replay pause</code> |
| <code>.director replay seek &lt;秒&gt;</code> | 客户端，联机受服务器权限限制 | 跳到指定时间。 | <code>.director replay seek 10</code> |
| <code>.director replay speed &lt;倍率&gt;</code> | 客户端，联机受服务器权限限制 | 调整回放速度。 | <code>.director replay speed 0.5</code> |
| <code>.director replay marker add &lt;标签&gt;</code> | 客户端，联机受服务器权限限制 | 在当前回放位置添加标记。 | <code>.director replay marker add start</code> |
| <code>.director replay marker list</code> | 客户端，联机受服务器权限限制 | 列出回放标记。 | <code>.director replay marker list</code> |
| <code>.director replay status</code> | 客户端，联机受服务器权限限制 | 检查回放状态。 | <code>.director replay status</code> |
| <code>.director replay exit</code> | 客户端，联机受服务器权限限制 | 退出回放。 | <code>.director replay exit</code> |
| <code>.director config status</code> | 客户端，联机受服务器权限限制 | 查看本机配置状态。 | <code>.director config status</code> |
| <code>.director config reload</code> | 客户端，联机受服务器权限限制 | 重读客户端设置。 | <code>.director config reload</code> |
| <code>.director config save</code> | 客户端，联机受服务器权限限制 | 保存客户端设置。 | <code>.director config save</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
