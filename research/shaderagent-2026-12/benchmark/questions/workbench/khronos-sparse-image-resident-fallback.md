# 虚拟纹理驻留与回退实景题

`workbench/khronos-sparse-image-resident-fallback` · 专项工程 · test

## 需要实现的行为

从屏幕梯度选级，查询稀疏页、跨页取样并在缺页时回退，返回命中 mip 和颜色。

## 宿主与输入

提供真实 Vulkan 纹理、五级 mip、页表和页物理槽。

## 提交接口

```text
GLSL ES 3.00 材质函数
```

## 评分

颜色和命中级各占一半，分别汇总全部条件和最差四分之一条件。

## 原始工程

[GitHub](https://github.com/KhronosGroup/Vulkan-Samples/blob/0a97dba1e71b8fa191afb012b784ebad477ccf5a/shaders/sparse_image/glsl/sparse.frag)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
