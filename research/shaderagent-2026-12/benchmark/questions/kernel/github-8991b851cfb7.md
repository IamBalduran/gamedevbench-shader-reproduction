# UV 变换下的纹理导数与法线解码

`kernel/github-8991b851cfb7` · 数值函数 · development

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。还原 ddx、ddy=2·输入−1。对每个向量先按 s=.1+3·yz 逐轴缩放，再逆时针旋转 2πx，得到 X,Y。256² 纹理的 LOD=.5log₂(max(1,256²|X|²,256²|Y|²))。输出 (X.x,X.y,LOD/10,sign(det[X,Y]))；行列式绝对值≤1e−6 时末项为0。

## 宿主与输入

列 0：xy dUV/dx 编码 zw dUV/dy 编码；列 1：x 旋转角/2π，yz 两轴缩放编码。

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
  "inputs": "列 0：xy dUV/dx 编码 zw dUV/dy 编码；列 1：x 旋转角/2π，yz 两轴缩放编码。"
}
```

## 原始工程

[GitHub](https://github.com/nvpro-samples/vk_gltf_renderer)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
