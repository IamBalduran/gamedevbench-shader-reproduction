# Physically-based sky

`compose/st-msXXDS` · 从空图实现完整场景 · test

## 需要实现的行为

先在参数空间积分视线到大气边缘的透射率，再以分子与气溶胶相函数积分大气散射及太阳方向贡献。为每个输出像素生成投影方向并采样所得数据，处理天顶/地平线/地面与日光，最后使用 ACES 风格色调映射和伽马编码。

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
    "numberOfReferenceBuffers": 2,
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "从蓝天向亮色地平线再过渡到较暗的地面，太阳方向形成宽而柔的亮区。观察时刻变化应改变散射而保留大气层次。",
  "mechanism": "先在参数空间积分视线到大气边缘的透射率，再以分子与气溶胶相函数积分大气散射及太阳方向贡献。为每个输出像素生成投影方向并采样所得数据，处理天顶/地平线/地面与日光，最后使用 ACES 风格色调映射和伽马编码。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/msXXDS)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
