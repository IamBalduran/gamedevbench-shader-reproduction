# 门户平面两侧的摄像机背景裁剪

`scene/st-lldcR8` · 补全固定渲染阶段 · test

## 需要实现的行为

按桌面相机重建室内、门洞、纹理背景和面积光，输出完整桌面主图。基准使用 mainImage 及桌面纹理路径，手机姿态和摄像头另外标明。

## 宿主与输入

只评作者桌面 mainImage 街景与原纹理，无 iOS 摄像头和实机位姿。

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
      "slot": 1,
      "pass": "A",
      "frame": "current",
      "filter": "nearest",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "type": "texture",
      "file": "../media/79520a3d3a0f4d3caa440802ef4362e99d54e12b1392973e4ea321840970a88a.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 3,
      "type": "texture",
      "file": "../media/8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "桌面相机看向一间深青灰色的几何长廊。前后有多根矩形立柱，中间细长的亮门洞透出另一侧白天的纹理；门洞只在开口区域可见。",
  "mechanism": "按桌面相机重建室内、门洞、纹理背景和面积光，输出完整桌面主图。基准使用 mainImage 及桌面纹理路径，手机姿态和摄像头另外标明。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/lldcR8)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
