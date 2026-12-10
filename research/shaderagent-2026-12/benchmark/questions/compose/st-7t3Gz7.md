# [TDF2021]Toy Duck

`compose/st-7t3Gz7` · 从空图实现完整场景 · test

## 需要实现的行为

用距离场构造玩具鸭、附属玩具、桌面与后方文字和布料，随原相机和时钟计算遮蔽、材质、灯光与焦深。把场景颜色传给最终图像，执行基于亮度与边缘的处理。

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
    "inputMedia": {}
  },
  "appearance": "浅色玩具鸭与旁边较小的物体摆在桌面上，暖红棕背景有虚化字样，柔和投影与浅景深分开主体与背景。",
  "mechanism": "用距离场构造玩具鸭、附属玩具、桌面与后方文字和布料，随原相机和时钟计算遮蔽、材质、灯光与焦深。把场景颜色传给最终图像，执行基于亮度与边缘的处理。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7t3Gz7)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
