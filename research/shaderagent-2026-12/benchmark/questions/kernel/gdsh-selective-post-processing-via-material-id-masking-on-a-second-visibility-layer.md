# 第二可见层的材质 ID 编解码与局部后处理

`kernel/gdsh-selective-post-processing-via-material-id-masking-on-a-second-visibility-layer` · 数值函数 · calibration

## 需要实现的行为

复现作者调试图层的 ID 解码与颜色分派。像素 R 减去 0.26；值<0.05 时为 ID 0，余下在 0.10、0.20、0.30、0.40、0.50 各自开区间 ±0.025 内的值分别映到 1–5，其余为 −1。底色各通道 0.05，ID 属于 {0,3,5} 时 R=0.8、属于 {1,3,4} 时 G=0.8、属于 {2,4,5} 时 B=0.8。输出调试底色和解码后的有符号 ID。

## 宿主与输入

C0.r 第二可见层掩码采样红分量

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
  "inputs": "C0.r 第二可见层掩码采样红分量"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/selective-post-processing-via-material-id-masking-on-a-second-visibility-layer/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
