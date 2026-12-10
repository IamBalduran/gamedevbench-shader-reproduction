# Spectral Cornell Box MIS + HWSS

`compose/st-clf3DX` · 从空图实现完整场景 · test

## 需要实现的行为

构造 Cornell 盒、面光和内部物体，按像素抖动光线并采样波长。用光源采样与材质采样的多重重要性权重合并直接及反弹辐射，把各波长贡献还原到颜色空间并通过浮点历史累积，输出稳定的最终室内照明。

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
        "file": "cbcbb5a6cfb55c36f8f021fbb0e3f69ac96339a39fa85cd96f2017a2192821b5.png",
        "size": [
          256,
          32
        ],
        "sha256": [
          "1b01e9a1fce77d8ec1c5c83ec736fe178c4e73be5b4d70fe360f469e2c7555a6"
        ]
      }
    }
  },
  "appearance": "从开口看入 Cornell 盒，左墙红、右墙绿，顶面中央为亮矩形光源，内部有高低不同的箱体。阴影和墙间颜色反射在连续采样中逐渐稳定。",
  "mechanism": "构造 Cornell 盒、面光和内部物体，按像素抖动光线并采样波长。用光源采样与材质采样的多重重要性权重合并直接及反弹辐射，把各波长贡献还原到颜色空间并通过浮点历史累积，输出稳定的最终室内照明。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/clf3DX)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
