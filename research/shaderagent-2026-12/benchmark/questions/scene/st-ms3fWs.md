# 协方差各向异性液面与折射

`scene/st-ms3fWs` · 补全固定渲染阶段 · test

## 需要实现的行为

读取粒子位置与邻域质量，积累局部中心及协方差，对矩阵做特征分解近似，整理各向异性椭球的方向与尺度；这些参数由后续液体光线追踪读取。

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
      "frame": "current",
      "filter": "nearest",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "波动的透明液面覆盖近处视野，暖红棕色环境映在水面上。波峰高光与凹处对背景纹理的折射方向不同。",
  "mechanism": "读取粒子位置与邻域质量，积累局部中心及协方差，对矩阵做特征分解近似，整理各向异性椭球的方向与尺度；这些参数由后续液体光线追踪读取。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ms3fWs)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
