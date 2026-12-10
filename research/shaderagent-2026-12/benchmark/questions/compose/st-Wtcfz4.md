# Multispectral Paint Blending

`compose/st-Wtcfz4` · 从空图实现完整场景 · test

## 需要实现的行为

将颜料颜色表示为多波段光谱，跨纹素储存与恢复各波段并依照鼠标/自动笔迹进行注入。平流颜料与运动场，在混合区累计光谱吸收，再转换为显示 RGB 与原纸面/纹理合成。

## 宿主与输入

自行提交 scene.json 和全部着色器；题目提供媒体、公开参考帧与空图。

## 提交接口

```text
GLSL ES 3.00, mainImage(out vec4,in vec2), user-provided full-screen vertex shader
```

## 评分

在四组画幅、时钟和交互条件下重放历史，比较最终帧和适用的阶段输出。各检查点评分见校准文件。

## 输入约束与工程细节

```json
{
  "requirements": {
    "inputABI": "GLSL ES 3.00, mainImage(out vec4,in vec2), user-provided full-screen vertex shader",
    "numberOfReferenceBuffers": 4,
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "40b3ec5c9dd4ccb1558c5dc27eb5ce9b3fd458dc01dff52eda5071e7d0cd528a"
        ]
      },
      "keyboard1": {
        "type": "keyboard"
      }
    }
  },
  "appearance": "多股青、蓝、紫和米色颜料在画面中扭曲相交。不同混合区域要保留综合色，而边界仍有颜料脉络。",
  "mechanism": "将颜料颜色表示为多波段光谱，跨纹素储存与恢复各波段并依照鼠标/自动笔迹进行注入。平流颜料与运动场，在混合区累计光谱吸收，再转换为显示 RGB 与原纸面/纹理合成。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Wtcfz4)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
