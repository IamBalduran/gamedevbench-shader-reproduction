# 亮度分层排线与笔触扰动

`kernel/gdsh-mobius-outline-hatching` · 数值函数 · calibration

## 需要实现的行为

多层排线密度与描边遮罩合成。各输入分量均落在 [0,1]，向量按题内说明解码。由暗到亮依次混合 A.z→A.y→A.x→白色。令层坐标 3Aw，分段作线性插值，Aw=1 得白色。纸张色 B.yzw 乘排线透射率并乘 (1−Bx)。返回最终 RGB 和排线透射率。

## 宿主与输入

第 0 列 RGB 为三层排线的实采样，W 为漫反射亮度
第 1 列 X 为边缘掩码，RGB 后三分量为纸张颜色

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
  "inputs": "第 0 列 RGB 为三层排线的实采样，W 为漫反射亮度\n第 1 列 X 为边缘掩码，RGB 后三分量为纸张颜色"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/mobius-outline-hatching/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
