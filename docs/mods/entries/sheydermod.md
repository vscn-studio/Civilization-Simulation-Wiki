<!-- generated:start -->
# 光影效果

| 项目 | 内容 |
| --- | --- |
| 模组名称 | SheyderMod |
| 模组 ID | <code>sheydermod</code> |
| 模组版本 | 2.1.1 |
| 声明运行端 | 客户端 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 界面、汉化与客户端工具 |

## 使用教程 {#guide}

在控制面板的状态页检查效果是否启用。先用性能预设，在同一地点分别切换体积雾、水面和动态阴影，观察帧率。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/sheydermod/config/default.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/sheydermod/config/default.json</code> | 定义 SheyderMod 各项默认图形效果参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>BlockLight</code> | 控制方块光源的阴影亮度和环境光下限。 |
| <code>BlockLight.AmbientFloor</code> | 包内值为 0.3。 |
| <code>BlockLight.DebugBakeLog</code> | 包内值为 false。 |
| <code>BlockLight.Enabled</code> | 包内值为 true。 |
| <code>BlockLight.RangeBlocks</code> | 包内值为 96。 |
| <code>BlockLight.ShadowBrightness</code> | 包内值为 0.7。 |
| <code>Bloom</code> | 控制高亮区域的泛光阈值、强度和范围。 |
| <code>Bloom.Enabled</code> | 包内值为 true。 |
| <code>Bloom.Intensity</code> | 包内值为 0.6。 |
| <code>Bloom.Radius</code> | 包内值为 0.9。 |
| <code>Bloom.Threshold</code> | 包内值为 0.5。 |
| <code>CloudShadows</code> | 控制云影的启用状态和强度。 |
| <code>CloudShadows.Debug</code> | 包内值为 false。 |
| <code>CloudShadows.Enabled</code> | 包内值为 true。 |
| <code>CloudShadows.Strength</code> | 包内值为 1。 |
| <code>ColorGrading</code> | 控制颜色分级效果的启用状态。 |
| <code>ColorGrading.Enabled</code> | 包内值为 false。 |
| <code>Deferred</code> | 控制延迟渲染及其调试选项。 |
| <code>Deferred.Debug</code> | 包内值为 false。 |
| <code>Deferred.DebugBakedBlockLight</code> | 包内值为 false。 |
| <code>Deferred.DebugRelightFloor</code> | 包内值为 false。 |
| <code>Deferred.Enabled</code> | 包内值为 true。 |
| <code>DynamicShadows</code> | 控制动态光源、实体与物品阴影的范围、更新预算及细节。 |
| <code>DynamicShadows.AnimatedShadowInterval</code> | 包内值为 2。 |
| <code>DynamicShadows.AnimatedShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.CaveFadeSeconds</code> | 包内值为 1。 |
| <code>DynamicShadows.CavePlacedStrength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.CaveStrength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.CustomCaveShadowStrength</code> | 包内值为 false。 |
| <code>DynamicShadows.Debug</code> | 包内值为 false。 |
| <code>DynamicShadows.DebugProfileLog</code> | 包内值为 false。 |
| <code>DynamicShadows.DebugUnshadowedLight</code> | 包内值为 false。 |
| <code>DynamicShadows.DistantWorldChangeInterval</code> | 包内值为 1。 |
| <code>DynamicShadows.DroppedItemShadowCount</code> | 包内值为 8。 |
| <code>DynamicShadows.Enabled</code> | 包内值为 true。 |
| <code>DynamicShadows.EntityLightCount</code> | 包内值为 24。 |
| <code>DynamicShadows.EntityShadowCount</code> | 包内值为 16。 |
| <code>DynamicShadows.EntityShadowRate</code> | 包内值为 60。 |
| <code>DynamicShadows.EntityShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.FarFreshCubesPerFrame</code> | 包内值为 2。 |
| <code>DynamicShadows.FluidRadius</code> | 包内值为 6。 |
| <code>DynamicShadows.FluidViewDistance</code> | 包内值为 12。 |
| <code>DynamicShadows.GrassShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.HandSideOffset</code> | 包内值为 0.15。 |
| <code>DynamicShadows.HandheldLightCount</code> | 包内值为 2。 |
| <code>DynamicShadows.HandheldLightShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.HeightOffset</code> | 包内值为 1.2。 |
| <code>DynamicShadows.ItemShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.MaxPlacedLights</code> | 包内值为 192。 |
| <code>DynamicShadows.MidTierDistance</code> | 包内值为 64。 |
| <code>DynamicShadows.MidTierLights</code> | 包内值为 32。 |
| <code>DynamicShadows.NearTierDistance</code> | 包内值为 24。 |
| <code>DynamicShadows.NearTierLights</code> | 包内值为 16。 |
| <code>DynamicShadows.PlacedLightShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.PlacedStrength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.PlayerFullRateRadius</code> | 包内值为 24。 |
| <code>DynamicShadows.PlayerShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.RadiusBlocks</code> | 包内值为 192。 |
| <code>DynamicShadows.RefreshBudget</code> | 包内值为 4。 |
| <code>DynamicShadows.Resolution</code> | 包内值为 256。 |
| <code>DynamicShadows.ShadowSoftness</code> | 包内值为 2.5。 |
| <code>DynamicShadows.Strength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.TierFadeSeconds</code> | 包内值为 0.2。 |
| <code>DynamicShadows.TransparentReceivers</code> | 包内值为 false。 |
| <code>DynamicShadows.WorldChangeRedrawsPerFrame</code> | 包内值为 1。 |
| <code>GodRays</code> | 控制光束效果的强度、范围、颜色和采样。 |
| <code>GodRays.BlueTint</code> | 包内值为 0.82。 |
| <code>GodRays.Blur</code> | 包内值为 1.27。 |
| <code>GodRays.Enabled</code> | 包内值为 true。 |
| <code>GodRays.Exposure</code> | 包内值为 0.5。 |
| <code>GodRays.LightSize</code> | 包内值为 0.35。 |
| <code>GodRays.Radius</code> | 包内值为 0.14。 |
| <code>GodRays.Samples</code> | 包内值为 16。 |
| <code>GodRays.SkyGlow</code> | 包内值为 1。 |
| <code>Gtao</code> | 控制环境光遮蔽强度、范围和采样。 |
| <code>Gtao.Enabled</code> | 包内值为 true。 |
| <code>Gtao.FoliageBaseDamp</code> | 包内值为 0.3。 |
| <code>Gtao.FoliageIntensity</code> | 包内值为 1。 |
| <code>Gtao.Intensity</code> | 包内值为 1。 |
| <code>Gtao.Power</code> | 包内值为 1.8。 |
| <code>Gtao.Radius</code> | 包内值为 0.75。 |
| <code>Gtao.Slices</code> | 包内值为 2。 |
| <code>Gtao.Steps</code> | 包内值为 6。 |
| <code>LensFlare</code> | 控制镜头光斑的亮度、颜色与形态。 |
| <code>LensFlare.Brightness</code> | 包内值为 0.3。 |
| <code>LensFlare.ColorMid1</code> | 包内值为 0.4。 |
| <code>LensFlare.ColorMid2</code> | 包内值为 0.75。 |
| <code>LensFlare.Enabled</code> | 包内值为 true。 |
| <code>LensFlare.PointBrightness</code> | 包内值为 1.2。 |
| <code>LensFlare.StreakBrightness</code> | 包内值为 0.6。 |
| <code>LensFlare.StreakLength</code> | 包内值为 0.3。 |
| <code>LensFlare.TintCenter.X</code> | 包内值为 1。 |
| <code>LensFlare.TintCenter.Y</code> | 包内值为 0.7。 |
| <code>LensFlare.TintCenter.Z</code> | 包内值为 0.35。 |
| <code>LensFlare.TintEdge.X</code> | 包内值为 0.2。 |
| <code>LensFlare.TintEdge.Y</code> | 包内值为 0.5。 |
| <code>LensFlare.TintEdge.Z</code> | 包内值为 0.95。 |
| <code>LensFlare.TintMid.X</code> | 包内值为 0.3。 |
| <code>LensFlare.TintMid.Y</code> | 包内值为 0.85。 |
| <code>LensFlare.TintMid.Z</code> | 包内值为 0.4。 |
| <code>MechShadows</code> | 控制机械相关阴影效果。 |
| <code>MechShadows.Enabled</code> | 包内值为 true。 |
| <code>Overexposure</code> | 控制过曝效果的强度、色温和眩光。 |
| <code>Overexposure.Enabled</code> | 包内值为 true。 |
| <code>Overexposure.Glare</code> | 包内值为 0.15。 |
| <code>Overexposure.Strength</code> | 包内值为 0.9。 |
| <code>Overexposure.Warmth</code> | 包内值为 0.75。 |
| <code>ShadowColor</code> | 控制阴影着色的启用状态、强度及调试显示。 |
| <code>ShadowColor.Debug</code> | 包内值为 false。 |
| <code>ShadowColor.Enabled</code> | 包内值为 true。 |
| <code>ShadowColor.Strength</code> | 包内值为 1.5。 |
| <code>Specular</code> | 控制镜面高光强度及相关材质处理。 |
| <code>Specular.BloomScale</code> | 包内值为 3.7。 |
| <code>Specular.Enabled</code> | 包内值为 true。 |
| <code>Specular.LampStrength</code> | 包内值为 1。 |
| <code>Specular.PrioritizeFactoryMaps</code> | 包内值为 false。 |
| <code>Specular.Strength</code> | 包内值为 1。 |
| <code>SubSurface</code> | 控制地表下方的光照散射与局部光斑效果。 |
| <code>SubSurface.BloomScale</code> | 包内值为 5。 |
| <code>SubSurface.ConeMin</code> | 包内值为 0.65。 |
| <code>SubSurface.ConeMinGrass</code> | 包内值为 0.3。 |
| <code>SubSurface.Enabled</code> | 包内值为 true。 |
| <code>SubSurface.SpotPower</code> | 包内值为 3。 |
| <code>SubSurface.SpotPowerGrass</code> | 包内值为 10。 |
| <code>SubSurface.Strength</code> | 包内值为 1.3。 |
| <code>SunShadows</code> | 控制太阳阴影的距离层级、深度精度和采样。 |
| <code>SunShadows.CasterReach</code> | 包内值为 160。 |
| <code>SunShadows.ColoredGlass</code> | 包内值为 true。 |
| <code>SunShadows.ColoredGlassSaturation</code> | 包内值为 10。 |
| <code>SunShadows.ColoredGlassStrength</code> | 包内值为 1。 |
| <code>SunShadows.CullToView</code> | 包内值为 true。 |
| <code>SunShadows.DebugColoredGlass</code> | 包内值为 false。 |
| <code>SunShadows.DebugColoredGlassProfile</code> | 包内值为 false。 |
| <code>SunShadows.DepthOnlySolids</code> | 包内值为 true。 |
| <code>SunShadows.DetailDistanceLevel</code> | 包内值为 0。 |
| <code>SunShadows.DetailShadows</code> | 包内值为 true。 |
| <code>SunShadows.DistantBuildBudgetMs</code> | 包内值为 1。 |
| <code>SunShadows.DistantShadows</code> | 包内值为 true。 |
| <code>SunShadows.Enabled</code> | 包内值为 true。 |
| <code>SunShadows.FarRange</code> | 包内值为 96。 |
| <code>SunShadows.FarSunwardDepth</code> | 包内值为 16。 |
| <code>SunShadows.HighPrecisionDepth</code> | 包内值为 false。 |
| <code>SunShadows.MidDistanceLevel</code> | 包内值为 0。 |
| <code>SunShadows.NearRange</code> | 包内值为 16。 |
| <code>SunShadows.NearSunwardDepth</code> | 包内值为 100。 |
| <code>SunShadows.Softness</code> | 包内值为 0。 |
| <code>SunShadows.SortFrontToBack</code> | 包内值为 true。 |
| <code>VolumetricFog</code> | 控制室外和室内体积雾、噪声、采样步数及调试显示。 |
| <code>VolumetricFog.Brightness</code> | 包内值为 1。 |
| <code>VolumetricFog.ColoredGlassSaturation</code> | 包内值为 8。 |
| <code>VolumetricFog.DebugLandMap</code> | 包内值为 false。 |
| <code>VolumetricFog.DebugRoomMask</code> | 包内值为 false。 |
| <code>VolumetricFog.Density</code> | 包内值为 0.008。 |
| <code>VolumetricFog.Enabled</code> | 包内值为 true。 |
| <code>VolumetricFog.EveningDensity</code> | 包内值为 0.0127。 |
| <code>VolumetricFog.FogStart</code> | 包内值为 0。 |
| <code>VolumetricFog.ForwardScattering</code> | 包内值为 0。 |
| <code>VolumetricFog.MaxFogDepth</code> | 包内值为 10。 |
| <code>VolumetricFog.NoiseDensity</code> | 包内值为 0.01。 |
| <code>VolumetricFog.NoiseEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.NoiseHeight</code> | 包内值为 5。 |
| <code>VolumetricFog.NoiseRadius</code> | 包内值为 24。 |
| <code>VolumetricFog.NoiseSize</code> | 包内值为 2.75。 |
| <code>VolumetricFog.NoiseStepCount</code> | 包内值为 8。 |
| <code>VolumetricFog.NoiseStrength</code> | 包内值为 0.2。 |
| <code>VolumetricFog.NoiseSunStretch</code> | 包内值为 2。 |
| <code>VolumetricFog.NoonDensity</code> | 包内值为 0.008。 |
| <code>VolumetricFog.OpenLandFog</code> | 包内值为 0.1。 |
| <code>VolumetricFog.RoomBrightness</code> | 包内值为 1。 |
| <code>VolumetricFog.RoomColoredGlass</code> | 包内值为 true。 |
| <code>VolumetricFog.RoomDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomEveningDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomNoonDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomStepCount</code> | 包内值为 16。 |
| <code>VolumetricFog.RoomsEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.Smoothing</code> | 包内值为 2.56。 |
| <code>VolumetricFog.StandardColoredGlass</code> | 包内值为 true。 |
| <code>VolumetricFog.StandardFogEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.StepCount</code> | 包内值为 16。 |
| <code>VolumetricFog.StormTintStrength</code> | 包内值为 1。 |
| <code>Water</code> | 控制水面效果、反射环境贴图、采样与画面处理。 |
| <code>Water.Blur</code> | 包内值为 0.4。 |
| <code>Water.Cubemap.Enabled</code> | 包内值为 true。 |
| <code>Water.Cubemap.MinDistance</code> | 包内值为 24。 |
| <code>Water.Cubemap.Resolution</code> | 包内值为 64。 |
| <code>Water.Cubemap.Strength</code> | 包内值为 0.8。 |
| <code>Water.Cubemap.UpdateRate</code> | 包内值为 0.15。 |
| <code>Water.Debug</code> | 包内值为 false。 |
| <code>Water.Distortion</code> | 包内值为 0.4。 |
| <code>Water.Downsample</code> | 包内值为 6。 |
| <code>Water.Enabled</code> | 包内值为 true。 |
| <code>Water.Grain</code> | 包内值为 0.1。 |
| <code>Water.LandSaturation</code> | 包内值为 1.3。 |
| <code>Water.Steps</code> | 包内值为 16。 |
| <code>Water.Strength</code> | 包内值为 0.8。 |
| <code>Water.Taa</code> | 包内值为 true。 |
| <code>WaterRipples</code> | 控制水面波纹及船只、木筏和鱼类活动产生的波纹。 |
| <code>WaterRipples.BoatIntensity</code> | 包内值为 1.6。 |
| <code>WaterRipples.Enabled</code> | 包内值为 true。 |
| <code>WaterRipples.FishIntensity</code> | 包内值为 2.3。 |
| <code>WaterRipples.Intensity</code> | 包内值为 3。 |
| <code>WaterRipples.Mode</code> | 包内值为 "Both"。 |
| <code>WaterRipples.RaftIntensity</code> | 包内值为 1。 |
| <code>WorldFog</code> | 控制世界雾的启用状态、浓度、渐隐距离和颜色表现。 |
| <code>WorldFog.Density</code> | 包内值为 0.43。 |
| <code>WorldFog.Enabled</code> | 包内值为 false。 |
| <code>WorldFog.FadeEnd</code> | 包内值为 610。 |
| <code>WorldFog.FadeStart</code> | 包内值为 25。 |
| <code>WorldFog.Saturation</code> | 包内值为 1.2。 |
| <code>WorldFog.SunScatter</code> | 包内值为 0.4。 |

</details>

<details><summary>assets/sheydermod/config/news.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/sheydermod/config/news.json</code> | 模组附带的版本与更新摘要元数据。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>entries</code> | 该文件为模组安装包附带的版本与更新摘要元数据。 |
| <code>entries[]</code> | 该文件为模组安装包附带的版本与更新摘要元数据。 |
| <code>entries[].items</code> | 该文件为模组安装包附带的版本与更新摘要元数据。 |
| <code>entries[].summary</code> | 该文件为模组安装包附带的版本与更新摘要元数据。 |
| <code>entries[].version</code> | 该文件为模组安装包附带的版本与更新摘要元数据。 |

</details>

<details><summary>assets/sheydermod/config/nil.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/sheydermod/config/nil.json</code> | 定义 SheyderMod 的图形效果配置值。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>BlockLight</code> | 控制方块光源的阴影亮度和环境光下限。 |
| <code>BlockLight.AmbientFloor</code> | 包内值为 0.56。 |
| <code>BlockLight.DebugBakeLog</code> | 包内值为 false。 |
| <code>BlockLight.Enabled</code> | 包内值为 false。 |
| <code>BlockLight.RangeBlocks</code> | 包内值为 96。 |
| <code>BlockLight.ShadowBrightness</code> | 包内值为 0.57。 |
| <code>Bloom</code> | 控制高亮区域的泛光阈值、强度和范围。 |
| <code>Bloom.Enabled</code> | 包内值为 true。 |
| <code>Bloom.Intensity</code> | 包内值为 0.9。 |
| <code>Bloom.Radius</code> | 包内值为 0。 |
| <code>Bloom.Threshold</code> | 包内值为 0。 |
| <code>CloudShadows</code> | 控制云影的启用状态和强度。 |
| <code>CloudShadows.Debug</code> | 包内值为 false。 |
| <code>CloudShadows.Enabled</code> | 包内值为 true。 |
| <code>CloudShadows.Strength</code> | 包内值为 0.55。 |
| <code>ColorGrading</code> | 控制颜色分级效果的启用状态。 |
| <code>ColorGrading.Enabled</code> | 包内值为 false。 |
| <code>Deferred</code> | 控制延迟渲染及其调试选项。 |
| <code>Deferred.Debug</code> | 包内值为 false。 |
| <code>Deferred.DebugBakedBlockLight</code> | 包内值为 false。 |
| <code>Deferred.DebugRelightFloor</code> | 包内值为 false。 |
| <code>Deferred.Enabled</code> | 包内值为 true。 |
| <code>DynamicShadows</code> | 控制动态光源、实体与物品阴影的范围、更新预算及细节。 |
| <code>DynamicShadows.AnimatedShadowInterval</code> | 包内值为 2。 |
| <code>DynamicShadows.AnimatedShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.CaveFadeSeconds</code> | 包内值为 1。 |
| <code>DynamicShadows.CavePlacedStrength</code> | 包内值为 0.7。 |
| <code>DynamicShadows.CaveStrength</code> | 包内值为 0.4。 |
| <code>DynamicShadows.CustomCaveShadowStrength</code> | 包内值为 true。 |
| <code>DynamicShadows.Debug</code> | 包内值为 false。 |
| <code>DynamicShadows.DebugProfileLog</code> | 包内值为 false。 |
| <code>DynamicShadows.DebugUnshadowedLight</code> | 包内值为 false。 |
| <code>DynamicShadows.DistantWorldChangeInterval</code> | 包内值为 1。 |
| <code>DynamicShadows.DroppedItemShadowCount</code> | 包内值为 8。 |
| <code>DynamicShadows.Enabled</code> | 包内值为 true。 |
| <code>DynamicShadows.EntityLightCount</code> | 包内值为 24。 |
| <code>DynamicShadows.EntityShadowCount</code> | 包内值为 32。 |
| <code>DynamicShadows.EntityShadowRate</code> | 包内值为 60。 |
| <code>DynamicShadows.EntityShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.FarFreshCubesPerFrame</code> | 包内值为 2。 |
| <code>DynamicShadows.FluidRadius</code> | 包内值为 6。 |
| <code>DynamicShadows.FluidViewDistance</code> | 包内值为 12。 |
| <code>DynamicShadows.GrassShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.HandSideOffset</code> | 包内值为 0.15。 |
| <code>DynamicShadows.HandheldLightCount</code> | 包内值为 32。 |
| <code>DynamicShadows.HandheldLightShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.HeightOffset</code> | 包内值为 1.2。 |
| <code>DynamicShadows.ItemShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.MaxPlacedLights</code> | 包内值为 384。 |
| <code>DynamicShadows.MidTierDistance</code> | 包内值为 256。 |
| <code>DynamicShadows.MidTierLights</code> | 包内值为 112。 |
| <code>DynamicShadows.NearTierDistance</code> | 包内值为 64。 |
| <code>DynamicShadows.NearTierLights</code> | 包内值为 32。 |
| <code>DynamicShadows.PlacedLightShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.PlacedStrength</code> | 包内值为 1。 |
| <code>DynamicShadows.PlayerFullRateRadius</code> | 包内值为 24。 |
| <code>DynamicShadows.PlayerShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.RadiusBlocks</code> | 包内值为 382。 |
| <code>DynamicShadows.RefreshBudget</code> | 包内值为 16。 |
| <code>DynamicShadows.Resolution</code> | 包内值为 1024。 |
| <code>DynamicShadows.ShadowSoftness</code> | 包内值为 2.5。 |
| <code>DynamicShadows.Strength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.TierFadeSeconds</code> | 包内值为 0.2。 |
| <code>DynamicShadows.TransparentReceivers</code> | 包内值为 false。 |
| <code>DynamicShadows.WorldChangeRedrawsPerFrame</code> | 包内值为 2。 |
| <code>GodRays</code> | 控制光束效果的强度、范围、颜色和采样。 |
| <code>GodRays.BlueTint</code> | 包内值为 0.46。 |
| <code>GodRays.Blur</code> | 包内值为 0.67。 |
| <code>GodRays.Enabled</code> | 包内值为 true。 |
| <code>GodRays.Exposure</code> | 包内值为 0.28。 |
| <code>GodRays.LightSize</code> | 包内值为 1。 |
| <code>GodRays.Radius</code> | 包内值为 0.14。 |
| <code>GodRays.Samples</code> | 包内值为 32。 |
| <code>GodRays.SkyGlow</code> | 包内值为 0.31。 |
| <code>Gtao</code> | 控制环境光遮蔽强度、范围和采样。 |
| <code>Gtao.Enabled</code> | 包内值为 true。 |
| <code>Gtao.FoliageBaseDamp</code> | 包内值为 0.21。 |
| <code>Gtao.FoliageIntensity</code> | 包内值为 0.89。 |
| <code>Gtao.Intensity</code> | 包内值为 2。 |
| <code>Gtao.Power</code> | 包内值为 2.73。 |
| <code>Gtao.Radius</code> | 包内值为 4。 |
| <code>Gtao.Slices</code> | 包内值为 4。 |
| <code>Gtao.Steps</code> | 包内值为 8。 |
| <code>LensFlare</code> | 控制镜头光斑的亮度、颜色与形态。 |
| <code>LensFlare.Brightness</code> | 包内值为 0.3。 |
| <code>LensFlare.ColorMid1</code> | 包内值为 0.4。 |
| <code>LensFlare.ColorMid2</code> | 包内值为 0.75。 |
| <code>LensFlare.Enabled</code> | 包内值为 true。 |
| <code>LensFlare.PointBrightness</code> | 包内值为 1.2。 |
| <code>LensFlare.StreakBrightness</code> | 包内值为 0.6。 |
| <code>LensFlare.StreakLength</code> | 包内值为 0.3。 |
| <code>LensFlare.TintCenter.X</code> | 包内值为 1。 |
| <code>LensFlare.TintCenter.Y</code> | 包内值为 0.7。 |
| <code>LensFlare.TintCenter.Z</code> | 包内值为 0.35。 |
| <code>LensFlare.TintEdge.X</code> | 包内值为 0.2。 |
| <code>LensFlare.TintEdge.Y</code> | 包内值为 0.5。 |
| <code>LensFlare.TintEdge.Z</code> | 包内值为 0.95。 |
| <code>LensFlare.TintMid.X</code> | 包内值为 0.3。 |
| <code>LensFlare.TintMid.Y</code> | 包内值为 0.85。 |
| <code>LensFlare.TintMid.Z</code> | 包内值为 0.4。 |
| <code>MechShadows</code> | 控制机械相关阴影效果。 |
| <code>MechShadows.Enabled</code> | 包内值为 true。 |
| <code>Overexposure</code> | 控制过曝效果的强度、色温和眩光。 |
| <code>Overexposure.Enabled</code> | 包内值为 true。 |
| <code>Overexposure.Glare</code> | 包内值为 0.5。 |
| <code>Overexposure.Strength</code> | 包内值为 1.5。 |
| <code>Overexposure.Warmth</code> | 包内值为 1。 |
| <code>ShadowColor</code> | 控制阴影着色的启用状态、强度及调试显示。 |
| <code>ShadowColor.Debug</code> | 包内值为 false。 |
| <code>ShadowColor.Enabled</code> | 包内值为 true。 |
| <code>ShadowColor.Strength</code> | 包内值为 1.35。 |
| <code>Specular</code> | 控制镜面高光强度及相关材质处理。 |
| <code>Specular.BloomScale</code> | 包内值为 2.83。 |
| <code>Specular.Enabled</code> | 包内值为 true。 |
| <code>Specular.LampStrength</code> | 包内值为 1.47。 |
| <code>Specular.PrioritizeFactoryMaps</code> | 包内值为 false。 |
| <code>Specular.Strength</code> | 包内值为 0.61。 |
| <code>SubSurface</code> | 控制地表下方的光照散射与局部光斑效果。 |
| <code>SubSurface.BloomScale</code> | 包内值为 1.72。 |
| <code>SubSurface.ConeMin</code> | 包内值为 0.18。 |
| <code>SubSurface.ConeMinGrass</code> | 包内值为 0.35。 |
| <code>SubSurface.Enabled</code> | 包内值为 true。 |
| <code>SubSurface.SpotPower</code> | 包内值为 2.6。 |
| <code>SubSurface.SpotPowerGrass</code> | 包内值为 1.2。 |
| <code>SubSurface.Strength</code> | 包内值为 1.4。 |
| <code>SunShadows</code> | 控制太阳阴影的距离层级、深度精度和采样。 |
| <code>SunShadows.CasterReach</code> | 包内值为 160。 |
| <code>SunShadows.ColoredGlass</code> | 包内值为 false。 |
| <code>SunShadows.ColoredGlassSaturation</code> | 包内值为 10。 |
| <code>SunShadows.ColoredGlassStrength</code> | 包内值为 1。 |
| <code>SunShadows.CullToView</code> | 包内值为 true。 |
| <code>SunShadows.DebugColoredGlass</code> | 包内值为 false。 |
| <code>SunShadows.DebugColoredGlassProfile</code> | 包内值为 false。 |
| <code>SunShadows.DepthOnlySolids</code> | 包内值为 true。 |
| <code>SunShadows.DetailDistanceLevel</code> | 包内值为 0。 |
| <code>SunShadows.DetailShadows</code> | 包内值为 true。 |
| <code>SunShadows.DistantBuildBudgetMs</code> | 包内值为 1。 |
| <code>SunShadows.DistantShadows</code> | 包内值为 true。 |
| <code>SunShadows.Enabled</code> | 包内值为 true。 |
| <code>SunShadows.FarRange</code> | 包内值为 128。 |
| <code>SunShadows.FarSunwardDepth</code> | 包内值为 16。 |
| <code>SunShadows.HighPrecisionDepth</code> | 包内值为 false。 |
| <code>SunShadows.MidDistanceLevel</code> | 包内值为 0。 |
| <code>SunShadows.NearRange</code> | 包内值为 16。 |
| <code>SunShadows.NearSunwardDepth</code> | 包内值为 100。 |
| <code>SunShadows.Softness</code> | 包内值为 0。 |
| <code>SunShadows.SortFrontToBack</code> | 包内值为 true。 |
| <code>VolumetricFog</code> | 控制室外和室内体积雾、噪声、采样步数及调试显示。 |
| <code>VolumetricFog.Brightness</code> | 包内值为 1.28。 |
| <code>VolumetricFog.ColoredGlassSaturation</code> | 包内值为 8。 |
| <code>VolumetricFog.DebugLandMap</code> | 包内值为 false。 |
| <code>VolumetricFog.DebugRoomMask</code> | 包内值为 false。 |
| <code>VolumetricFog.Density</code> | 包内值为 0.0275。 |
| <code>VolumetricFog.Enabled</code> | 包内值为 true。 |
| <code>VolumetricFog.EveningDensity</code> | 包内值为 0.0176。 |
| <code>VolumetricFog.FogStart</code> | 包内值为 0。 |
| <code>VolumetricFog.ForwardScattering</code> | 包内值为 0。 |
| <code>VolumetricFog.MaxFogDepth</code> | 包内值为 10。 |
| <code>VolumetricFog.NoiseDensity</code> | 包内值为 0.01。 |
| <code>VolumetricFog.NoiseEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.NoiseHeight</code> | 包内值为 5。 |
| <code>VolumetricFog.NoiseRadius</code> | 包内值为 24。 |
| <code>VolumetricFog.NoiseSize</code> | 包内值为 2.75。 |
| <code>VolumetricFog.NoiseStepCount</code> | 包内值为 8。 |
| <code>VolumetricFog.NoiseStrength</code> | 包内值为 0.2。 |
| <code>VolumetricFog.NoiseSunStretch</code> | 包内值为 2。 |
| <code>VolumetricFog.NoonDensity</code> | 包内值为 0.0067。 |
| <code>VolumetricFog.OpenLandFog</code> | 包内值为 0.1。 |
| <code>VolumetricFog.RoomBrightness</code> | 包内值为 1。 |
| <code>VolumetricFog.RoomColoredGlass</code> | 包内值为 true。 |
| <code>VolumetricFog.RoomDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomEveningDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomNoonDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomStepCount</code> | 包内值为 16。 |
| <code>VolumetricFog.RoomsEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.Smoothing</code> | 包内值为 2.56。 |
| <code>VolumetricFog.StandardColoredGlass</code> | 包内值为 true。 |
| <code>VolumetricFog.StandardFogEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.StepCount</code> | 包内值为 24。 |
| <code>VolumetricFog.StormTintStrength</code> | 包内值为 1。 |
| <code>Water</code> | 控制水面效果、反射环境贴图、采样与画面处理。 |
| <code>Water.Blur</code> | 包内值为 0.6。 |
| <code>Water.Cubemap.Enabled</code> | 包内值为 true。 |
| <code>Water.Cubemap.MinDistance</code> | 包内值为 26。 |
| <code>Water.Cubemap.Resolution</code> | 包内值为 160。 |
| <code>Water.Cubemap.Strength</code> | 包内值为 1。 |
| <code>Water.Cubemap.UpdateRate</code> | 包内值为 0.15。 |
| <code>Water.Debug</code> | 包内值为 false。 |
| <code>Water.Distortion</code> | 包内值为 0.3。 |
| <code>Water.Downsample</code> | 包内值为 1。 |
| <code>Water.Enabled</code> | 包内值为 true。 |
| <code>Water.Grain</code> | 包内值为 0。 |
| <code>Water.LandSaturation</code> | 包内值为 2。 |
| <code>Water.Steps</code> | 包内值为 32。 |
| <code>Water.Strength</code> | 包内值为 1.7。 |
| <code>Water.Taa</code> | 包内值为 false。 |
| <code>WaterRipples</code> | 控制水面波纹及船只、木筏和鱼类活动产生的波纹。 |
| <code>WaterRipples.BoatIntensity</code> | 包内值为 1.6。 |
| <code>WaterRipples.Enabled</code> | 包内值为 true。 |
| <code>WaterRipples.FishIntensity</code> | 包内值为 2.3。 |
| <code>WaterRipples.Intensity</code> | 包内值为 3。 |
| <code>WaterRipples.Mode</code> | 包内值为 "Both"。 |
| <code>WaterRipples.RaftIntensity</code> | 包内值为 1。 |
| <code>WorldFog</code> | 控制世界雾的启用状态、浓度、渐隐距离和颜色表现。 |
| <code>WorldFog.Density</code> | 包内值为 0.43。 |
| <code>WorldFog.Enabled</code> | 包内值为 false。 |
| <code>WorldFog.FadeEnd</code> | 包内值为 610。 |
| <code>WorldFog.FadeStart</code> | 包内值为 25。 |
| <code>WorldFog.Saturation</code> | 包内值为 1.2。 |
| <code>WorldFog.SunScatter</code> | 包内值为 0.4。 |

</details>

<details><summary>assets/sheydermod/config/performance.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/sheydermod/config/performance.json</code> | 定义 SheyderMod 的性能档图形效果配置值。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>BlockLight</code> | 控制方块光源的阴影亮度和环境光下限。 |
| <code>BlockLight.AmbientFloor</code> | 包内值为 0.3。 |
| <code>BlockLight.DebugBakeLog</code> | 包内值为 false。 |
| <code>BlockLight.Enabled</code> | 包内值为 false。 |
| <code>BlockLight.RangeBlocks</code> | 包内值为 96。 |
| <code>BlockLight.ShadowBrightness</code> | 包内值为 0.7。 |
| <code>Bloom</code> | 控制高亮区域的泛光阈值、强度和范围。 |
| <code>Bloom.Enabled</code> | 包内值为 false。 |
| <code>Bloom.Intensity</code> | 包内值为 0.6。 |
| <code>Bloom.Radius</code> | 包内值为 0.9。 |
| <code>Bloom.Threshold</code> | 包内值为 0.5。 |
| <code>CloudShadows</code> | 控制云影的启用状态和强度。 |
| <code>CloudShadows.Debug</code> | 包内值为 false。 |
| <code>CloudShadows.Enabled</code> | 包内值为 false。 |
| <code>CloudShadows.Strength</code> | 包内值为 1。 |
| <code>ColorGrading</code> | 控制颜色分级效果的启用状态。 |
| <code>ColorGrading.Enabled</code> | 包内值为 false。 |
| <code>Deferred</code> | 控制延迟渲染及其调试选项。 |
| <code>Deferred.Debug</code> | 包内值为 false。 |
| <code>Deferred.DebugBakedBlockLight</code> | 包内值为 false。 |
| <code>Deferred.DebugRelightFloor</code> | 包内值为 false。 |
| <code>Deferred.Enabled</code> | 包内值为 true。 |
| <code>DynamicShadows</code> | 控制动态光源、实体与物品阴影的范围、更新预算及细节。 |
| <code>DynamicShadows.AnimatedShadowInterval</code> | 包内值为 2。 |
| <code>DynamicShadows.AnimatedShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.CaveFadeSeconds</code> | 包内值为 1。 |
| <code>DynamicShadows.CavePlacedStrength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.CaveStrength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.CustomCaveShadowStrength</code> | 包内值为 false。 |
| <code>DynamicShadows.Debug</code> | 包内值为 false。 |
| <code>DynamicShadows.DebugProfileLog</code> | 包内值为 false。 |
| <code>DynamicShadows.DebugUnshadowedLight</code> | 包内值为 false。 |
| <code>DynamicShadows.DistantWorldChangeInterval</code> | 包内值为 1。 |
| <code>DynamicShadows.DroppedItemShadowCount</code> | 包内值为 16。 |
| <code>DynamicShadows.Enabled</code> | 包内值为 false。 |
| <code>DynamicShadows.EntityLightCount</code> | 包内值为 16。 |
| <code>DynamicShadows.EntityShadowCount</code> | 包内值为 24。 |
| <code>DynamicShadows.EntityShadowRate</code> | 包内值为 60。 |
| <code>DynamicShadows.EntityShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.FarFreshCubesPerFrame</code> | 包内值为 2。 |
| <code>DynamicShadows.FluidRadius</code> | 包内值为 6。 |
| <code>DynamicShadows.FluidViewDistance</code> | 包内值为 12。 |
| <code>DynamicShadows.GrassShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.HandSideOffset</code> | 包内值为 0.15。 |
| <code>DynamicShadows.HandheldLightCount</code> | 包内值为 1。 |
| <code>DynamicShadows.HandheldLightShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.HeightOffset</code> | 包内值为 1.2。 |
| <code>DynamicShadows.ItemShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.MaxPlacedLights</code> | 包内值为 128。 |
| <code>DynamicShadows.MidTierDistance</code> | 包内值为 64。 |
| <code>DynamicShadows.MidTierLights</code> | 包内值为 32。 |
| <code>DynamicShadows.NearTierDistance</code> | 包内值为 24。 |
| <code>DynamicShadows.NearTierLights</code> | 包内值为 16。 |
| <code>DynamicShadows.PlacedLightShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.PlacedStrength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.PlayerFullRateRadius</code> | 包内值为 24。 |
| <code>DynamicShadows.PlayerShadows</code> | 包内值为 true。 |
| <code>DynamicShadows.RadiusBlocks</code> | 包内值为 128。 |
| <code>DynamicShadows.RefreshBudget</code> | 包内值为 4。 |
| <code>DynamicShadows.Resolution</code> | 包内值为 512。 |
| <code>DynamicShadows.ShadowSoftness</code> | 包内值为 2.5。 |
| <code>DynamicShadows.Strength</code> | 包内值为 0.75。 |
| <code>DynamicShadows.TierFadeSeconds</code> | 包内值为 0.2。 |
| <code>DynamicShadows.TransparentReceivers</code> | 包内值为 false。 |
| <code>DynamicShadows.WorldChangeRedrawsPerFrame</code> | 包内值为 1。 |
| <code>GodRays</code> | 控制光束效果的强度、范围、颜色和采样。 |
| <code>GodRays.BlueTint</code> | 包内值为 1。 |
| <code>GodRays.Blur</code> | 包内值为 1.27。 |
| <code>GodRays.Enabled</code> | 包内值为 true。 |
| <code>GodRays.Exposure</code> | 包内值为 0.5。 |
| <code>GodRays.LightSize</code> | 包内值为 0.35。 |
| <code>GodRays.Radius</code> | 包内值为 0.14。 |
| <code>GodRays.Samples</code> | 包内值为 16。 |
| <code>GodRays.SkyGlow</code> | 包内值为 1。 |
| <code>Gtao</code> | 控制环境光遮蔽强度、范围和采样。 |
| <code>Gtao.Enabled</code> | 包内值为 true。 |
| <code>Gtao.FoliageBaseDamp</code> | 包内值为 0.3。 |
| <code>Gtao.FoliageIntensity</code> | 包内值为 1。 |
| <code>Gtao.Intensity</code> | 包内值为 1。 |
| <code>Gtao.Power</code> | 包内值为 1.8。 |
| <code>Gtao.Radius</code> | 包内值为 0.75。 |
| <code>Gtao.Slices</code> | 包内值为 2。 |
| <code>Gtao.Steps</code> | 包内值为 6。 |
| <code>LensFlare</code> | 控制镜头光斑的亮度、颜色与形态。 |
| <code>LensFlare.Brightness</code> | 包内值为 0.3。 |
| <code>LensFlare.ColorMid1</code> | 包内值为 0.4。 |
| <code>LensFlare.ColorMid2</code> | 包内值为 0.75。 |
| <code>LensFlare.Enabled</code> | 包内值为 false。 |
| <code>LensFlare.PointBrightness</code> | 包内值为 1.2。 |
| <code>LensFlare.StreakBrightness</code> | 包内值为 0.6。 |
| <code>LensFlare.StreakLength</code> | 包内值为 0.3。 |
| <code>LensFlare.TintCenter.X</code> | 包内值为 1。 |
| <code>LensFlare.TintCenter.Y</code> | 包内值为 0.7。 |
| <code>LensFlare.TintCenter.Z</code> | 包内值为 0.35。 |
| <code>LensFlare.TintEdge.X</code> | 包内值为 0.2。 |
| <code>LensFlare.TintEdge.Y</code> | 包内值为 0.5。 |
| <code>LensFlare.TintEdge.Z</code> | 包内值为 0.95。 |
| <code>LensFlare.TintMid.X</code> | 包内值为 0.3。 |
| <code>LensFlare.TintMid.Y</code> | 包内值为 0.85。 |
| <code>LensFlare.TintMid.Z</code> | 包内值为 0.4。 |
| <code>MechShadows</code> | 控制机械相关阴影效果。 |
| <code>MechShadows.Enabled</code> | 包内值为 false。 |
| <code>Overexposure</code> | 控制过曝效果的强度、色温和眩光。 |
| <code>Overexposure.Enabled</code> | 包内值为 false。 |
| <code>Overexposure.Glare</code> | 包内值为 0.15。 |
| <code>Overexposure.Strength</code> | 包内值为 0.9。 |
| <code>Overexposure.Warmth</code> | 包内值为 0.75。 |
| <code>ShadowColor</code> | 控制阴影着色的启用状态、强度及调试显示。 |
| <code>ShadowColor.Debug</code> | 包内值为 false。 |
| <code>ShadowColor.Enabled</code> | 包内值为 false。 |
| <code>ShadowColor.Strength</code> | 包内值为 1。 |
| <code>Specular</code> | 控制镜面高光强度及相关材质处理。 |
| <code>Specular.BloomScale</code> | 包内值为 3.7。 |
| <code>Specular.Enabled</code> | 包内值为 false。 |
| <code>Specular.LampStrength</code> | 包内值为 0.75。 |
| <code>Specular.PrioritizeFactoryMaps</code> | 包内值为 false。 |
| <code>Specular.Strength</code> | 包内值为 0.75。 |
| <code>SubSurface</code> | 控制地表下方的光照散射与局部光斑效果。 |
| <code>SubSurface.BloomScale</code> | 包内值为 5。 |
| <code>SubSurface.ConeMin</code> | 包内值为 0.65。 |
| <code>SubSurface.ConeMinGrass</code> | 包内值为 0.3。 |
| <code>SubSurface.Enabled</code> | 包内值为 false。 |
| <code>SubSurface.SpotPower</code> | 包内值为 3。 |
| <code>SubSurface.SpotPowerGrass</code> | 包内值为 10。 |
| <code>SubSurface.Strength</code> | 包内值为 1.3。 |
| <code>SunShadows</code> | 控制太阳阴影的距离层级、深度精度和采样。 |
| <code>SunShadows.CasterReach</code> | 包内值为 160。 |
| <code>SunShadows.ColoredGlass</code> | 包内值为 false。 |
| <code>SunShadows.ColoredGlassSaturation</code> | 包内值为 10。 |
| <code>SunShadows.ColoredGlassStrength</code> | 包内值为 1。 |
| <code>SunShadows.CullToView</code> | 包内值为 true。 |
| <code>SunShadows.DebugColoredGlass</code> | 包内值为 false。 |
| <code>SunShadows.DebugColoredGlassProfile</code> | 包内值为 false。 |
| <code>SunShadows.DepthOnlySolids</code> | 包内值为 true。 |
| <code>SunShadows.DetailDistanceLevel</code> | 包内值为 0。 |
| <code>SunShadows.DetailShadows</code> | 包内值为 true。 |
| <code>SunShadows.DistantBuildBudgetMs</code> | 包内值为 1。 |
| <code>SunShadows.DistantShadows</code> | 包内值为 true。 |
| <code>SunShadows.Enabled</code> | 包内值为 true。 |
| <code>SunShadows.FarRange</code> | 包内值为 128。 |
| <code>SunShadows.FarSunwardDepth</code> | 包内值为 16。 |
| <code>SunShadows.HighPrecisionDepth</code> | 包内值为 false。 |
| <code>SunShadows.MidDistanceLevel</code> | 包内值为 0。 |
| <code>SunShadows.NearRange</code> | 包内值为 16。 |
| <code>SunShadows.NearSunwardDepth</code> | 包内值为 100。 |
| <code>SunShadows.Softness</code> | 包内值为 0。 |
| <code>SunShadows.SortFrontToBack</code> | 包内值为 true。 |
| <code>VolumetricFog</code> | 控制室外和室内体积雾、噪声、采样步数及调试显示。 |
| <code>VolumetricFog.Brightness</code> | 包内值为 1。 |
| <code>VolumetricFog.ColoredGlassSaturation</code> | 包内值为 8。 |
| <code>VolumetricFog.DebugLandMap</code> | 包内值为 false。 |
| <code>VolumetricFog.DebugRoomMask</code> | 包内值为 false。 |
| <code>VolumetricFog.Density</code> | 包内值为 0.008。 |
| <code>VolumetricFog.Enabled</code> | 包内值为 false。 |
| <code>VolumetricFog.EveningDensity</code> | 包内值为 0.0127。 |
| <code>VolumetricFog.FogStart</code> | 包内值为 0。 |
| <code>VolumetricFog.ForwardScattering</code> | 包内值为 0。 |
| <code>VolumetricFog.MaxFogDepth</code> | 包内值为 10。 |
| <code>VolumetricFog.NoiseDensity</code> | 包内值为 0.01。 |
| <code>VolumetricFog.NoiseEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.NoiseHeight</code> | 包内值为 5。 |
| <code>VolumetricFog.NoiseRadius</code> | 包内值为 24。 |
| <code>VolumetricFog.NoiseSize</code> | 包内值为 2.75。 |
| <code>VolumetricFog.NoiseStepCount</code> | 包内值为 8。 |
| <code>VolumetricFog.NoiseStrength</code> | 包内值为 0.2。 |
| <code>VolumetricFog.NoiseSunStretch</code> | 包内值为 2。 |
| <code>VolumetricFog.NoonDensity</code> | 包内值为 0.008。 |
| <code>VolumetricFog.OpenLandFog</code> | 包内值为 0.1。 |
| <code>VolumetricFog.RoomBrightness</code> | 包内值为 1。 |
| <code>VolumetricFog.RoomColoredGlass</code> | 包内值为 false。 |
| <code>VolumetricFog.RoomDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomEveningDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomNoonDensity</code> | 包内值为 0.0256。 |
| <code>VolumetricFog.RoomStepCount</code> | 包内值为 16。 |
| <code>VolumetricFog.RoomsEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.Smoothing</code> | 包内值为 2.56。 |
| <code>VolumetricFog.StandardColoredGlass</code> | 包内值为 false。 |
| <code>VolumetricFog.StandardFogEnabled</code> | 包内值为 true。 |
| <code>VolumetricFog.StepCount</code> | 包内值为 16。 |
| <code>VolumetricFog.StormTintStrength</code> | 包内值为 1。 |
| <code>Water</code> | 控制水面效果、反射环境贴图、采样与画面处理。 |
| <code>Water.Blur</code> | 包内值为 0.4。 |
| <code>Water.Cubemap.Enabled</code> | 包内值为 true。 |
| <code>Water.Cubemap.MinDistance</code> | 包内值为 24。 |
| <code>Water.Cubemap.Resolution</code> | 包内值为 64。 |
| <code>Water.Cubemap.Strength</code> | 包内值为 1。 |
| <code>Water.Cubemap.UpdateRate</code> | 包内值为 0.15。 |
| <code>Water.Debug</code> | 包内值为 false。 |
| <code>Water.Distortion</code> | 包内值为 0.4。 |
| <code>Water.Downsample</code> | 包内值为 6。 |
| <code>Water.Enabled</code> | 包内值为 false。 |
| <code>Water.Grain</code> | 包内值为 0.1。 |
| <code>Water.LandSaturation</code> | 包内值为 1.3。 |
| <code>Water.Steps</code> | 包内值为 16。 |
| <code>Water.Strength</code> | 包内值为 1。 |
| <code>Water.Taa</code> | 包内值为 true。 |
| <code>WaterRipples</code> | 控制水面波纹及船只、木筏和鱼类活动产生的波纹。 |
| <code>WaterRipples.BoatIntensity</code> | 包内值为 1.6。 |
| <code>WaterRipples.Enabled</code> | 包内值为 false。 |
| <code>WaterRipples.FishIntensity</code> | 包内值为 2.3。 |
| <code>WaterRipples.Intensity</code> | 包内值为 3。 |
| <code>WaterRipples.Mode</code> | 包内值为 "Both"。 |
| <code>WaterRipples.RaftIntensity</code> | 包内值为 1。 |
| <code>WorldFog</code> | 控制世界雾的启用状态、浓度、渐隐距离和颜色表现。 |
| <code>WorldFog.Density</code> | 包内值为 0.43。 |
| <code>WorldFog.Enabled</code> | 包内值为 false。 |
| <code>WorldFog.FadeEnd</code> | 包内值为 610。 |
| <code>WorldFog.FadeStart</code> | 包内值为 25。 |
| <code>WorldFog.Saturation</code> | 包内值为 1.2。 |
| <code>WorldFog.SunScatter</code> | 包内值为 0.4。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
