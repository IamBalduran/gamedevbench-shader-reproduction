# 视差遮挡的自阴影与轮廓裁切

`kernel/gdsh-improved-spom-with-outline-detection-and-self-shadowing` · 数值函数 · test

## 需要实现的行为

视差高度场沿光线的自遮挡。各输入分量均落在 [0,1]，向量按题内说明解码。第 j 步的遮挡盈余为 height[j]−(X+(j+1)·.25Y+.03Z)。取最大正盈余 P。软可见率=1−smoothstep(0,.01+.25W,P)。输出 P、软可见率、二元可见率、超过阈值的步数/4。

## 宿主与输入

第 0 列 四个沿光线的地形样高
第 1 列 X 为起始高度，Y 为光线每步爬升量，Z 为偏差，W 为半影软度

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
  "inputs": "第 0 列 四个沿光线的地形样高\n第 1 列 X 为起始高度，Y 为光线每步爬升量，Z 为偏差，W 为半影软度"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/improved-spom-with-outline-detection-and-self-shadowing/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
