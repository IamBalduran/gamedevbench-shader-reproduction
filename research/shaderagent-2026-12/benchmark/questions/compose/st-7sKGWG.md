# Importance sampled glass 

`compose/st-7sKGWG` · 从空图实现完整场景 · test

## 需要实现的行为

对玻璃距离场求交，用微表面法线、波长和折射率决定折射或 Fresnel 反射，按重要性权重采样环境图。保存之前帧的样本并持续更新像素辐射，最后呈现已积累的玻璃和背后环境。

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
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "cube1": {
        "type": "cube",
        "files": [
          "585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58.jpg",
          "585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_1.jpg",
          "585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_2.jpg",
          "585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_3.jpg",
          "585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_4.jpg",
          "585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_5.jpg"
        ],
        "size": [
          512,
          512
        ],
        "sha256": [
          "fafe42ba889f0044eb805642cf5ee2efc3e760f62d1a024ade4b824cb8b69f20",
          "7384caff7afe27e1d430ac06accff6f6d19f2f88667bd4cbf51848a407231e1d",
          "955e60e36ee7ab3f4a50145f30625ad630fe9c79ac7a6a49454c614123d9ab25",
          "a60a3c088d2d94191f8aac8109621bc35d36ca0fcd0f8a2e1c410816c69ffef2",
          "2a330f8c516fed16f6bea28a825bf19443d312861723b5ee9dca929903f2bce8",
          "e8e6f8f0d4d445c475760e691f97f3586d0f259c17b79065531d788b4d390195"
        ]
      },
      "texture1": {
        "type": "texture",
        "file": "cb49c003b454385aa9975733aff4571c62182ccdda480aaba9a8d250014f00ec.png",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "54ad95664c4e751aa31d449291f1e7af0731fed996b76b663e2fe0a53e118e65"
        ]
      }
    }
  },
  "appearance": "通透的不规则玻璃体漂在虚化的棕金色环境中。高光、内部多次折返和轮廓折射应随采样积累变稳定。",
  "mechanism": "对玻璃距离场求交，用微表面法线、波长和折射率决定折射或 Fresnel 反射，按重要性权重采样环境图。保存之前帧的样本并持续更新像素辐射，最后呈现已积累的玻璃和背后环境。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7sKGWG)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
