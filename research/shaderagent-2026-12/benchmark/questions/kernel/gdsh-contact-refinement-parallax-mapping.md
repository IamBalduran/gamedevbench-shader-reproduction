# 两阶段接触精化的视差交点搜索

`kernel/gdsh-contact-refinement-parallax-mapping` · 数值函数 · development

## 需要实现的行为

在离散高度层内细化接触位置。各输入分量均落在 [0,1]，向量按题内说明解码。层深 0、1/3、2/3、1，以层深−(1−高度) 为有符号间隙。找第一个非负样本，在其与前一层之间按两端间隙线性求零点。首层即命中取 0，全未命中取 1。返回修正 UV、接触深度和命中标志。

## 宿主与输入

第 0 列 四个等距深度的高度纹理采样
第 1 列 XY 为起始 UV，ZW 编码总视差位移 2ZW−1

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
  "inputs": "第 0 列 四个等距深度的高度纹理采样\n第 1 列 XY 为起始 UV，ZW 编码总视差位移 2ZW−1"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/contact-refinement-parallax-mapping/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
