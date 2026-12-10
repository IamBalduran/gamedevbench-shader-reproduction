# 岸线折射的前景拒绝与浅水吸收色

`kernel/gdsh-absorption-based-stylized-water` · 数值函数 · test

## 需要实现的行为

基于相对深度的水下吸收和深水色。各输入分量均落在 [0,1]，向量按题内说明解码。d=clamp(厚度/max(.01,深度距离),0,1)，B=1−exp(−4·Cw·d)。先将屏幕色减去吸收色乘 B 并截至 [0,1]，再按 B² 向深水色过渡。返回颜色及 B。

## 宿主与输入

第 0 列 RGB 为屏幕色，W 为水体厚度
第 1 列 RGB 为吸收系数，W 为深度距离
第 2 列 RGB 为深水对向色，W 为吸收强度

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
  "inputs": "第 0 列 RGB 为屏幕色，W 为水体厚度\n第 1 列 RGB 为吸收系数，W 为深度距离\n第 2 列 RGB 为深水对向色，W 为吸收强度"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/absorption-based-stylized-water/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
