# 通过驻留表把虚拟 UV 映射到实际图集页

`kernel/wicked-vt-atlas-lookup` · 数值函数 · development

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。P=2^(1+min(3,floor(4z)))。页内坐标 q=fract(UV·P)，物理图集每轴 8 页，物理页索引 p=min(7,floor(8·col1.xy))，边框 b=0.125·col1.z。RG=(p+b+(1−2b)q)/8，未驻留(w<0.5)时 RG 为零。BA=q，UV=1 按 repeat 处理。

## 宿主与输入

列 0：xy 虚拟 UV，z 选择每轴虚拟页数；列 1：xy 物理页坐标，z 页内边框比例，w 驻留。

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
  "inputs": "列 0：xy 虚拟 UV，z 选择每轴虚拟页数；列 1：xy 物理页坐标，z 页内边框比例，w 驻留。"
}
```

## 原始工程

[GitHub](https://github.com/turanszkij/WickedEngine/blob/b96676a414f47eb6866c8db56102336fa2849032/WickedEngine/shaders/ShaderInterop_Renderer.h)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
