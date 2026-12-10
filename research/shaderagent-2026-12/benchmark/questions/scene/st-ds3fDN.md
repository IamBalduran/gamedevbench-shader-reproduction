# 球面行走出射点与次表面染色

`scene/st-ds3fDN` · 补全固定渲染阶段 · calibration

## 需要实现的行为

求交带孔的皮肤实体与地盘，结合粗糙镜面、直接光及内部散射。输出加权累计的皮肤辐射，交给已提供的色调映射。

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
  "appearance": "灰蓝背景上有一块浅棕、带圆孔的软组织立方体，放在暗色圆盘上。薄边透暖光，孔内明显较暗，粗糙高光弱于直接透射处。",
  "mechanism": "求交带孔的皮肤实体与地盘，结合粗糙镜面、直接光及内部散射。输出加权累计的皮肤辐射，交给已提供的色调映射。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ds3fDN)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
