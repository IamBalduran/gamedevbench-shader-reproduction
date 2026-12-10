# 高度蒙版风摆、压倒与薄叶背光

`kernel/gdsh-subsurface-scattering-foliage-with-trampling-and-wind` · 数值函数 · calibration

## 需要实现的行为

叶片背光透射波瓣。各输入分量均落在 [0,1]，向量按题内说明解码。三方向解码为 2v−1 并归一。根据作者 GetSss 求 k=clamp(dot(−L+N·Aw,V),0,1)，P=1+7Cw。返回 k、k^P、厚度乘 k^P 和正面 Lambert。

## 宿主与输入

第 0 列 XYZ 编码法线，W 为法线扭曲强度
第 1 列 XYZ 编码观察方向，W 为叶片厚度
第 2 列 XYZ 编码入射光方向，W 调整指数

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
  "inputs": "第 0 列 XYZ 编码法线，W 为法线扭曲强度\n第 1 列 XYZ 编码观察方向，W 为叶片厚度\n第 2 列 XYZ 编码入射光方向，W 调整指数"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/subsurface-scattering-foliage-with-trampling-and-wind/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
