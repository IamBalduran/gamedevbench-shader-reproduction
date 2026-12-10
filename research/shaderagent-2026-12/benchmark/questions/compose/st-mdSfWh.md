# Branching Flow Slime Mold

`compose/st-mdSfWh` · 从空图实现完整场景 · test

## 需要实现的行为

在反馈网格中初始化方向与浓度，逐步推进分枝流、扩散和交互扰动。将多次更新后的场转换成密度、梯度与高度，并用阴影和调色展示从核心向外分裂的网状结构。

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
      }
    }
  },
  "appearance": "暗色背景上的核心由蓝紫色变到红、黄、绿，向外分出细密的枝状流痕。细枝的路径随模拟历史形成。",
  "mechanism": "在反馈网格中初始化方向与浓度，逐步推进分枝流、扩散和交互扰动。将多次更新后的场转换成密度、梯度与高度，并用阴影和调色展示从核心向外分裂的网状结构。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mdSfWh)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
