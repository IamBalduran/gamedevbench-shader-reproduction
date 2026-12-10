# 用弯曲法线记录半球中未遮挡的方向

`scene/st-dtsfzS` · 补全固定渲染阶段 · test

## 需要实现的行为

追踪建筑距离场得到表面，沿半球方向测量遮挡，估算弯曲法线与环境遮蔽。用弯曲方向而非简单法线查询给定天空与辐照度立方体，合成檐下、柱间和明面。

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
      "type": "cube",
      "files": [
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_1.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_2.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_3.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_4.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_5.jpg"
      ],
      "vflip": false,
      "filter": "mipmap",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "cube",
      "files": [
        "../media/550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663.png",
        "../media/550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_1.png",
        "../media/550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_2.png",
        "../media/550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_3.png",
        "../media/550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_4.png",
        "../media/550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_5.png"
      ],
      "vflip": false,
      "filter": "mipmap",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "带绿色石柱的建筑模型放在浅色地面，暗缝位于柱间与檐下。朝向开放天空的表面与深凹处应有不同的间接光。",
  "mechanism": "追踪建筑距离场得到表面，沿半球方向测量遮挡，估算弯曲法线与环境遮蔽。用弯曲方向而非简单法线查询给定天空与辐照度立方体，合成檐下、柱间和明面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/dtsfzS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
