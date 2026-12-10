# 随表面受光改变覆盖率的半色调网点

`kernel/three-webgpu_tsl_halftone` · 数值函数 · test

## 需要实现的行为

定向受光控制半色调网点覆盖。各输入分量均落在 [0,1]，向量按题内说明解码。将 UV 转 2πX 后乘频率 2+floor(12Y)。取 fract 后到格心的欧氏距离 d。半径 r=.48·sqrt(1−照明)，宽度 w=.005+.06Aw。输出 d、r、1−smoothstep(r−w,r+w,d) 和角度的余弦。

## 宿主与输入

第 0 列 XY 是屏幕单位格坐标，Z 为照明量，W 为抗锯齿半宽比例
第 1 列 X 控制网点旋转角，Y 控制频率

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
  "inputs": "第 0 列 XY 是屏幕单位格坐标，Z 为照明量，W 为抗锯齿半宽比例\n第 1 列 X 控制网点旋转角，Y 控制频率"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_tsl_halftone.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
