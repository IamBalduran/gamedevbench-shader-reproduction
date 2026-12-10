# 接触硬化软阴影实景题

`workbench/filament-pcss-shadow` · 专项工程 · test

## 需要实现的行为

渲染固定几何的阴影深度，搜索遮挡物并恢复随光源半径和接触距离变化的半影。

## 宿主与输入

提供深度贴图、逆 Z、矩阵、灯光与原 Filament 采样表。

## 提交接口

```text
GLSL ES 3.00 材质函数
```

## 评分

分别衡量阴影过渡、最终着色及六次受控光源或高度变化。

## 原始工程

[GitHub](https://github.com/google/filament/blob/003e5005713cba55cbd3f3a423c472000b96b868/shaders/src/shadowing.fs#L304)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
