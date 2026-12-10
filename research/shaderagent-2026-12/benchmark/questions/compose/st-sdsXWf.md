# Ukiyo-e Japanese Woodblock Print

`compose/st-sdsXWf` · 从空图实现完整场景 · test

## 需要实现的行为

将天空、云、山、地面、树和前后景细节按遮挡次序绘制，用有扰动的轮廓和硬色块形成木版分色效果。叠加给定的纸纹、套色偏移和画框，使山水构图随时间连续变化。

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
    "numberOfReferenceBuffers": 0,
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "0c7bf5fe9462d5bffbd11126e82908e39be3ce56220d900f633d58fb432e56f5.png",
        "size": [
          256,
          256
        ],
        "sha256": [
          "b785bc13249f177f1a525653acf7e869278d5d741891bde411a07c4b126c3f10"
        ]
      }
    }
  },
  "appearance": "横向浮世绘风格景片有米黄色纸边，蓝灰色远山、赭黄地面和点状秋色树冠层层排列。色块轮廓和纸墨质感都应保留。",
  "mechanism": "将天空、云、山、地面、树和前后景细节按遮挡次序绘制，用有扰动的轮廓和硬色块形成木版分色效果。叠加给定的纸纹、套色偏移和画框，使山水构图随时间连续变化。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdsXWf)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
