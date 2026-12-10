# 发束透明排序 · 逐像素链表与有限深度缓冲

`kernel/tressfx-ppll` · 数值函数 · test

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。按深度升序，等深按节点原索引升序，取最前 K=1+min(3,floor(4x)) 个。由近到远累加 C+=T·alpha·灰度，T*=1−alpha。输出 (C,T,最远保留深度,K/4)。避免使用输入顺序或忽略层容量。

## 宿主与输入

列 0：4个链表节点的深度；列 1：4个节点的 alpha；列 2：4个节点的线性灰度；列 3：x 每像素最多保留层数。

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
  "inputs": "列 0：4个链表节点的深度；列 1：4个节点的 alpha；列 2：4个节点的线性灰度；列 3：x 每像素最多保留层数。"
}
```

## 原始工程

[GitHub](https://github.com/GPUOpen-Effects/TressFX/blob/ba0bdacdfb964e38522fda812bf23169bc5fa603/src/Shaders/TressFXPPLL.hlsl)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
