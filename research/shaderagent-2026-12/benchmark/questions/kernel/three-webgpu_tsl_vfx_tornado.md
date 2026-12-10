# 柱面径向 UV 的扭转与发光带

`kernel/three-webgpu_tsl_vfx_tornado` · 数值函数 · test

## 需要实现的行为

旋风曲面半径与双周期摆动。各输入分量均落在 [0,1]，向量按题内说明解码。令角度 A=2πAy，半径 R=(2Bx·(Ax−By))²+Aw+.05 sin(20(Ax−Az)+2A)。输出 (R cos A,Ax,R sin A,R)。

## 宿主与输入

第 0 列 X 为高度，Y 为方位角比例，Z 为时间，W 为基准半径
第 1 列 X 为抛物强度，Y 为高度偏移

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
  "inputs": "第 0 列 X 为高度，Y 为方位角比例，Z 为时间，W 为基准半径\n第 1 列 X 为抛物强度，Y 为高度偏移"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_tsl_vfx_tornado.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
