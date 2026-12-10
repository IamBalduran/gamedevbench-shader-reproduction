# 位移海面 LOD 渐变与雅可比白沫

`kernel/github-55a30a7e4dec` · 数值函数 · calibration

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。梯度解码 2a−1，先按 LOD 插值出矩阵 G；k=1.5x，J=det(I+kG)，白沫=clamp((.25+.7z−J)/max(.05,w),0,1)。输出 (J,白沫,Gxx,Gzz)，保留翻折产生的负 J。

## 宿主与输入

列 0：精细带位移梯度 xx,xz,zx,zz 的编码；列 1：x 水平挤压因子 y LOD 混合 z 起泡阈值因子 w 过渡宽度；列 2：粗级四个梯度编码。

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
  "inputs": "列 0：精细带位移梯度 xx,xz,zx,zz 的编码；列 1：x 水平挤压因子 y LOD 混合 z 起泡阈值因子 w 过渡宽度；列 2：粗级四个梯度编码。"
}
```

## 原始工程

[GitHub](https://github.com/tessarakkt/godot4-oceanfft)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
