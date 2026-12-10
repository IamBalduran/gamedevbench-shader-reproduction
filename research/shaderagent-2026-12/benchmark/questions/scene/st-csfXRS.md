# 显式微结构的遮蔽与各向异性高光

`scene/st-csfXRS` · 补全固定渲染阶段 · development

## 需要实现的行为

按各向异性微表面分布生成新的反射样本，合并蓝噪声等输入和上一帧像素，输出主场景的累积辐射及原有历史分量。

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
      "type": "texture",
      "file": "../media/bd6464771e47eed832c5eb2cd85cdc0bfc697786b903bfd30f890f9d4fc36657.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "pass": "A",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 3,
      "type": "texture",
      "file": "../media/cb49c003b454385aa9975733aff4571c62182ccdda480aaba9a8d250014f00ec.png",
      "vflip": true,
      "filter": "nearest",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "深色背景上的蓝色斜椭球向一侧倾斜，反射高光沿表面方向被拉长。蓝色基底与亮斑边界随粗糙度和采样变化。",
  "mechanism": "按各向异性微表面分布生成新的反射样本，合并蓝噪声等输入和上一帧像素，输出主场景的累积辐射及原有历史分量。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csfXRS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
