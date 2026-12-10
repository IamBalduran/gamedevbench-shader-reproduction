# 程序飞溅遮罩的融合与断裂

`kernel/gdsh-procedural-metaballic-splash` · 数值函数 · test

## 需要实现的行为

溅射尾迹的有界线段距离场。各输入分量均落在 [0,1]，向量按题内说明解码。将点投影到线段，参数截至 [0,1]。退化线段参数取零。取点到投影的距离减 .25Bz 为有符号距离 D，半宽 H=.005+.08Bw。返回投影参数、D、1−smoothstep(−H,H,D) 及无符号距离。

## 宿主与输入

第 0 列 XY 为像素点，ZW 为线段起点
第 1 列 XY 为终点，Z 为笔划半径，W 为边缘羽化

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
  "inputs": "第 0 列 XY 为像素点，ZW 为线段起点\n第 1 列 XY 为终点，Z 为笔划半径，W 为边缘羽化"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/procedural-metaballic-splash/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
