# 应力与位移反馈生成干泥裂纹材质

`scene/st-7s3BzN` · 补全固定渲染阶段 · test

## 需要实现的行为

从反馈网格的邻域和刚度场估计应力，鼠标施力时加入局部扰动，再更新位移与衰减。输出 XY 应力、ZW 位移，使下游沿裂缝形成起伏。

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
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "棕沙色的湿泥表面逐渐分裂为圆钝而不规则的泥块，较暗裂缝互相连通，裂缘有浅色高光，历史帧决定裂纹发展。",
  "mechanism": "从反馈网格的邻域和刚度场估计应力，鼠标施力时加入局部扰动，再更新位移与衰减。输出 XY 应力、ZW 位移，使下游沿裂缝形成起伏。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7s3BzN)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
