# Nebula 18

`compose/st-Ws3yzH` · 从空图实现完整场景 · calibration

## 需要实现的行为

按输入噪声及交互状态建立星云的采样参数。在有界体积内沿相机射线对多尺度密度、颜色和透射率前向积分，与背景星点和暗空间合成；时间改变时云层内部亮丝与稀薄区域应连续变化。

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
        "file": "f735bee5b64ef98879dc618b016ecf7939a5756040c2cde21ccb15e69a6e1cfb.png",
        "size": [
          256,
          256
        ],
        "sha256": [
          "e59217a8eecc2e90bfbe7bb163dfcdd90de155bb35e4e904484ede91b8c0f36d"
        ]
      },
      "keyboard1": {
        "type": "keyboard"
      },
      "texture2": {
        "type": "texture",
        "file": "3083c722c0c738cad0f468383167a0d246f91af2bfa373e9c5c094fb8c8413e0.png",
        "size": [
          64,
          64
        ],
        "sha256": [
          "6c43a9a9e21bfb8bea1c1b4454206c85651c0abda657ecd3535b1f9e4e4805b4"
        ]
      }
    }
  },
  "appearance": "暗宇宙背景上悬着一团玫红和紫色星云，中心发亮，向外分成细丝及疏松尘埃，背景有微弱星点。",
  "mechanism": "按输入噪声及交互状态建立星云的采样参数。在有界体积内沿相机射线对多尺度密度、颜色和透射率前向积分，与背景星点和暗空间合成；时间改变时云层内部亮丝与稀薄区域应连续变化。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Ws3yzH)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
