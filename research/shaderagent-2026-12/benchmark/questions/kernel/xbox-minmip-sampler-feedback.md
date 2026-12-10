# 以硬件 sampler feedback 记录最细请求 LOD

`kernel/xbox-minmip-sampler-feedback` · 数值函数 · test

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。这四次访问落在同一反馈区域。量化 L(x)=min(7,floor(8x))，仅权重严格大于 .5 的访问写反馈。R=与旧值合并的最细 mip/7，G=本批最细 mip/7（空批为1），B=有效访问数/4，A=此批是否降低旧值。

## 宿主与输入

列 0：四次访问请求的归一化 mip；列 1：四次访问是否实际发生；列 2：x 现有反馈单元内 mip。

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
  "inputs": "列 0：四次访问请求的归一化 mip；列 1：四次访问是否实际发生；列 2：x 现有反馈单元内 mip。"
}
```

## 原始工程

[GitHub](https://github.com/microsoft/Xbox-GDK-Samples/blob/b1e77b6ac10f95b07296025fda171ca2ddc42dbe/Samples/IntroGraphics/SimpleSamplerFeedback/PixelShader.hlsl)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
