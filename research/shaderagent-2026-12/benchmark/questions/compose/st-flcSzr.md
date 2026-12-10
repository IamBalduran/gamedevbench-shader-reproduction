# Hybrid Virtual Particle Fluid

`compose/st-flcSzr` · 从空图实现完整场景 · test

## 需要实现的行为

初始化粒子与速度场，在粒子和网格之间传递质量、速度和力，按邻域分布与边界更新下一帧。用更新后的密度和运动生成最终画面，并保留作者交互模式与环境图参与的材质显示。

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
      "keyboard1": {
        "type": "keyboard"
      },
      "cube1": {
        "type": "cube",
        "files": [
          "0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785.png",
          "0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_1.png",
          "0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_2.png",
          "0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_3.png",
          "0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_4.png",
          "0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_5.png"
        ],
        "size": [
          64,
          64
        ],
        "sha256": [
          "1032b4f5ce9a5a6d60c5f2a96c15bb83a9a49f38e2cadf0b60d157dd56aed05d",
          "2a02e4cfd6c5831448b8aa72f28e41666c0e38a6ab33c411a4157badf3c9fc9a",
          "81f65a5a351094cb01c516e0564d277360027da4f93310f761ea669af7925c68",
          "214510704ec60f8ce79448a42e40767f91aec4cc13224b2816445791e636f674",
          "a7a344e17b6a4b5270d4131a1c53fe4315ca34ab17abbb72ecce67496f69964e",
          "9d3cfda971008059e0b65c4b920b1634d40d1274b06518a7124fe18e10e5c49c"
        ]
      }
    }
  },
  "appearance": "浅蓝背景中出现红黄高能区，红色中心与黄边卷成上下相对的涡旋，起始分界随流体输运卷曲。",
  "mechanism": "初始化粒子与速度场，在粒子和网格之间传递质量、速度和力，按邻域分布与边界更新下一帧。用更新后的密度和运动生成最终画面，并保留作者交互模式与环境图参与的材质显示。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/flcSzr)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
