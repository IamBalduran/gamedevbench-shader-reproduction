# 四邻域位置重建动态布面法线

`kernel/three-webgpu_compute_cloth` · 数值函数 · test

## 需要实现的行为

布面四邻点重建定向法线。各输入分量均落在 [0,1]，向量按题内说明解码。用 R−L 与 U−D 的叉积求有向面积向量，前三通道输出单位法线，W 为叉积长度的一半。叉积长度小于 1e−8 时法线输出零。

## 宿主与输入

第 0 列 左邻 XYZ
第 1 列 右邻 XYZ
第 2 列 下邻 XYZ
第 3 列 上邻 XYZ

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
  "inputs": "第 0 列 左邻 XYZ\n第 1 列 右邻 XYZ\n第 2 列 下邻 XYZ\n第 3 列 上邻 XYZ"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_compute_cloth.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
