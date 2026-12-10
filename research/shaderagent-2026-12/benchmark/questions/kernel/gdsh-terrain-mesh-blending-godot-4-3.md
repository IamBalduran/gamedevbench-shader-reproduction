# 岩壁与地面的世界空间接缝过渡

`kernel/gdsh-terrain-mesh-blending-godot-4-3` · 数值函数 · development

## 需要实现的行为

地貌合并的三平面权重与 Overlay 遮罩。各输入分量均落在 [0,1]，向量按题内说明解码。三轴权重按 abs(2XYZ−1)^(1+7W) 后归一，零法线取等权。按权重混合三个遮罩得 M，再按 M<.5 输出 2M·Bw，否则 1−2(1−M)(1−Bw)。返回三轴权重与合成值。

## 宿主与输入

第 0 列 XYZ 解码世界法线，W 为投影锐度
第 1 列 XYZ 为三个投影的遮罩，W 为过渡纹理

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
  "inputs": "第 0 列 XYZ 解码世界法线，W 为投影锐度\n第 1 列 XYZ 为三个投影的遮罩，W 为过渡纹理"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/terrain-mesh-blending-godot-4-3/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
