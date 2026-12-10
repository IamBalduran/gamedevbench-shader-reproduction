# 回向光源的逆反射波瓣

`kernel/three-webgpu_materials_retroreflection` · 数值函数 · test

## 需要实现的行为

道路反光材料的逆反射峰与基底受光。各输入分量均落在 [0,1]，向量按题内说明解码。各方向解码为 2v−1 并归一化。设 L·V 截为 [0,1]，幂指数 2+62(1−粗糙度)²。逆反射项为强度乘幂瓣和 max(N·L,0)。返回 N·L 正部、L·V 正部、功率瓣、逆反射项。

## 宿主与输入

第 0 列 XYZ 编码法线，W 为峰强度
第 1 列 XYZ 编码朝向光源方向，W 为表面粗糙度
第 2 列 XYZ 编码朝向观察者方向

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
  "inputs": "第 0 列 XYZ 编码法线，W 为峰强度\n第 1 列 XYZ 编码朝向光源方向，W 为表面粗糙度\n第 2 列 XYZ 编码朝向观察者方向"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_materials_retroreflection.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
