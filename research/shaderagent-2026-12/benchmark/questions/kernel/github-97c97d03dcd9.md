# 连接光源与相机子路径的光照采样

`kernel/github-97c97d03dcd9` · 数值函数 · development

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。法线 N(v)=normalize(2x−1,2y−1,.05+.95z)。从光顶点指向眼顶点的方向 u，距离平方 d²<1e−7 则输出零。c=max(dot(N光,u),0)·abs(dot(N眼,−u))，G=c/max(.025,d²)，功率启发式 w=p²/(p²+q²+.0001)。输出(光路通量·可见性·G·w,G,w,c)。

## 宿主与输入

列 0：xyz 光路顶点法线编码 w 光路通量；列 1：xyz 双面眼路顶点法线编码 w 本策略 PDF；列 2：xyz 光顶点位置 w 竞争 PDF；列 3：xyz 眼顶点位置 w 可见性。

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
  "inputs": "列 0：xyz 光路顶点法线编码 w 光路通量；列 1：xyz 双面眼路顶点法线编码 w 本策略 PDF；列 2：xyz 光顶点位置 w 竞争 PDF；列 3：xyz 眼顶点位置 w 可见性。"
}
```

## 原始工程

[GitHub](https://github.com/erichlof/THREE.js-PathTracing-Renderer)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
