# 像素海面的太阳反光带与分层色块

`kernel/gdsh-procedural-pixelated-sea-shader` · 数值函数 · test

## 需要实现的行为

水面反射场景的镜像与折射扰动。各输入分量均落在 [0,1]，向量按题内说明解码。平均两个波纹样本并减 .5，乘 Bz 扰动屏幕 X。镜像 Y 为 mix(1−Az,0,Aw)。返回反射 UV、水平偏移和 UV 位于单位方形的标志。

## 宿主与输入

第 0 列 XY 为屏幕 UV，Z 为水面总高度，W 为水体内部纵坐标
第 1 列 XY 是两次反向滚动的波纹样本，Z 为折射强度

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
  "inputs": "第 0 列 XY 为屏幕 UV，Z 为水面总高度，W 为水体内部纵坐标\n第 1 列 XY 是两次反向滚动的波纹样本，Z 为折射强度"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/procedural-pixelated-sea-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
