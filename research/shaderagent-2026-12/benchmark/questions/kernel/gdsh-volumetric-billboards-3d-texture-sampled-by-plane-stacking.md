# 相机朝向的树冠体纹理切片与 alpha 裁切

`kernel/gdsh-volumetric-billboards-3d-texture-sampled-by-plane-stacking` · 数值函数 · development

## 需要实现的行为

切片广告板的三维坐标与透明裁剪。各输入分量均落在 [0,1]，向量按题内说明解码。切片数 S=2+floor(30Bx)，层号 min(S−1,floor(AzS))。层中心坐标 (i+.5)/S。alpha 低于 By 时丢弃。返回纹理 UV、层中心和保留后的 alpha。

## 宿主与输入

第 0 列 XYZ 是盒内局部采样坐标，W 为原始切片 alpha
第 1 列 X 控制切片数，Y 为 alpha 阈值

## 提交接口

```text
vec4 solve(int row)
```

## 评分

正常、边界、输入干预和保留样本分别占 20%、20%、30%、30%。同一行四个浮点分量都在题面容差内才计对。

## 输入约束与工程细节

```json
{
  "atol": 0.0002,
  "rtol": 0.002,
  "inputs": "第 0 列 XYZ 是盒内局部采样坐标，W 为原始切片 alpha\n第 1 列 X 控制切片数，Y 为 alpha 阈值"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/volumetric-billboards-3d-texture-sampled-by-plane-stacking/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
