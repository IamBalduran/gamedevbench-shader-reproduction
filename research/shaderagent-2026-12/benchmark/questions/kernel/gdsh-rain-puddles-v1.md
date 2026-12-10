# 湿区掩码与多相雨滴法线响应

`kernel/gdsh-rain-puddles-v1` · 数值函数 · test

## 需要实现的行为

雨滴图集的相位门控和法线重建。各输入分量均落在 [0,1]，向量按题内说明解码。t=fract(Bx+Aa)，包络 p=clamp(.8By+.2−t,0,1)，振幅 k=sin(π·clamp((t−1+Ar)·20,0,5))·p。以 GB 解码的方向乘 k，补 Z=1 后单位化。返回法线 XYZ 和 k。

## 宿主与输入

第 0 列 RGBA 为涟漪数据图实采样，R 为环进程，GB 编码方向，A 为相位偏移
第 1 列 X 为时钟，Y 为图层权重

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
  "inputs": "第 0 列 RGBA 为涟漪数据图实采样，R 为环进程，GB 编码方向，A 为相位偏移\n第 1 列 X 为时钟，Y 为图层权重"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/rain-puddles-v1/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
