# 1D SAT + scanline bokeh

`compose/st-7dGSR3` · 从空图实现完整场景 · test

## 需要实现的行为

读取源照片及辅助纹理，以扫描线方式构建水平求和表并维护跨帧构建进度。由焦距/颜色条件计算景深采样区间，利用区间和重建散景亮斑，执行原有颜色变换，输出对焦的街道照片。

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
    "numberOfReferenceBuffers": 1,
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "e6e5631ce1237ae4c05b3563eda686400a401df4548d0f9fad40ecac1659c46c.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "81c28c65b034a4cd924f4254d82d7fe1ba451c8a7c735dc9da73ee782bd885ac"
        ]
      },
      "texture2": {
        "type": "texture",
        "file": "8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "40b3ec5c9dd4ccb1558c5dc27eb5ce9b3fd458dc01dff52eda5071e7d0cd528a"
        ]
      }
    }
  },
  "appearance": "弯曲的城市街道和建筑构成背景照片，不同深度的光点与建筑边缘受到横向散焦；仍可认出道路中心和两侧立面。",
  "mechanism": "读取源照片及辅助纹理，以扫描线方式构建水平求和表并维护跨帧构建进度。由焦距/颜色条件计算景深采样区间，利用区间和重建散景亮斑，执行原有颜色变换，输出对焦的街道照片。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7dGSR3)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
