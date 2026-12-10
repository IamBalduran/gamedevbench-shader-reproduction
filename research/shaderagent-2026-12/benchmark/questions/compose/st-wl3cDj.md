#  Water Surface Simulation

`compose/st-wl3cDj` · 从空图实现完整场景 · test

## 需要实现的行为

维护水面高度、速度及交互参数；把输入扰动注入网格，沿邻域逐步传播和衰减，同时更新渲染所用的导数数据。最终对网格做双三次重建并用表面梯度计算水纹亮暗。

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
    "numberOfReferenceBuffers": 3,
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "keyboard1": {
        "type": "keyboard"
      }
    }
  },
  "appearance": "橙粉色水面上出现数处弯曲的同心水纹，亮边与相邻暗边成对传播。波纹叠加过程中保留平滑的静水区域。",
  "mechanism": "维护水面高度、速度及交互参数；把输入扰动注入网格，沿邻域逐步传播和衰减，同时更新渲染所用的导数数据。最终对网格做双三次重建并用表面梯度计算水纹亮暗。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wl3cDj)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
