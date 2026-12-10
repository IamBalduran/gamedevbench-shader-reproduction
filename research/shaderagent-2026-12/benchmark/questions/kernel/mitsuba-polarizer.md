# 串联偏振片的消光与重新透光

`kernel/mitsuba-polarizer` · 数值函数 · development

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。还原 Stokes I=x，QUV=I·(2yzw−1)。顺次通过两个理想线偏振片。每片角 θ=πa，c=cos(2θ),s=sin(2θ)，J=(I+Qc+Us)/2，更新(I,Q,U,V)=(J,Jc,Js,0)。输出最终四个带符号分量；不要夹紧 Q、U。

## 宿主与输入

列 0：x 入射强度；yzw 编码 QUV/(2I)+.5；列 1：xy 两个偏振片的轴角/π。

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
  "inputs": "列 0：x 入射强度；yzw 编码 QUV/(2I)+.5；列 1：xy 两个偏振片的轴角/π。"
}
```

## 原始工程

[GitHub](https://github.com/mitsuba-renderer/mitsuba3/blob/aa01500f57770a4ef0b067693cae08b3e8a2ac73/src/bsdfs/polarizer.cpp)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
