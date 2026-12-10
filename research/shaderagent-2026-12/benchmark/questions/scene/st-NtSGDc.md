# 折射后的线段光束重建与历史累积

`scene/st-NtSGDc` · 补全固定渲染阶段 · test

## 需要实现的行为

求透明几何的入射、内部和出射光路，计算本帧辐射并与历史累积，保存供最终呈现的能量与原约定的辅助分量。

## 宿主与输入

冻结其余着色阶段，按完整反馈历史运行并比较最终帧。

## 提交接口

```text
void mainImage(out vec4 color, in vec2 pixel)
```

## 评分

在四组画幅、时钟和交互条件下重放历史，比较最终帧和适用的阶段输出。各检查点评分见校准文件。

## 输入约束与工程细节

```json
{
  "channels": [
    {
      "slot": 0,
      "pass": "A",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "黑底中一束蓝金色光从透明多面体中穿行并折射向外。边界、交点高光和离开透明体后的色散须彼此衔接。",
  "mechanism": "求透明几何的入射、内部和出射光路，计算本帧辐射并与历史累积，保存供最终呈现的能量与原约定的辅助分量。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/NtSGDc)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
