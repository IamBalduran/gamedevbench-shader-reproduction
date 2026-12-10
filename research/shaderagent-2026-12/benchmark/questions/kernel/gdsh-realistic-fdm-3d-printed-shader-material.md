# 沿打印方向生成 FDM 层纹与远距滤波

`kernel/gdsh-realistic-fdm-3d-printed-shader-material` · 数值函数 · development

## 需要实现的行为

打印层纹的法线编码和像素抗锯齿。各输入分量均落在 [0,1]，向量按题内说明解码。层数 L=1+floor(24Ay)，相位 fract(Ax·L)π。衰减 aa=Aw·(1−smoothstep(.2,1,Az·L))。按作者法线图正负约定返回 (.5+.5cos(相位)aa,.5,.5+.5sin(相位)aa,aa)。

## 宿主与输入

第 0 列 X 为沿打印轴的位置，Y 控制层数，Z 为像素足迹，W 为层纹强度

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
  "inputs": "第 0 列 X 为沿打印轴的位置，Y 控制层数，Z 为像素足迹，W 为层纹强度"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/realistic-fdm-3d-printed-shader-material/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
