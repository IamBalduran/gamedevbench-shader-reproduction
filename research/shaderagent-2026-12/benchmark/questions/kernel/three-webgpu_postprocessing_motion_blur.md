# 速度缓冲驱动的物体运动模糊

`kernel/three-webgpu_postprocessing_motion_blur` · 数值函数 · test

## 需要实现的行为

速度缓冲的对称运动模糊采样。各输入分量均落在 [0,1]，向量按题内说明解码。固定 9 个样本，索引 k=min(8,floor(9Y))，沿速度采样的位置为 UV+速度·快门·(k/8−0.5)。输出采样 UV、三角形权重 1−abs(k−4)/5、越出单位正方形时的有效性。

## 宿主与输入

第 0 列 XY 为当前 UV，ZW 编码速度 2ZW−1
第 1 列 X 为快门比例，Y 为手工选取的离散采样索引比例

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
  "inputs": "第 0 列 XY 为当前 UV，ZW 编码速度 2ZW−1\n第 1 列 X 为快门比例，Y 为手工选取的离散采样索引比例"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_postprocessing_motion_blur.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
