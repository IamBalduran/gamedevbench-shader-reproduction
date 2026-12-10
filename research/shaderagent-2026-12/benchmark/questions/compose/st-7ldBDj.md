# Anaglyph XOR-City

`compose/st-7ldBDj` · 从空图实现完整场景 · test

## 需要实现的行为

用 XOR 规则及重复盒构造城市几何，沿左右眼偏移的射线分别求交。求法线、软阴影与雾，再把两路颜色按立体通道与原点击/视角逻辑组合成最终影像。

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
    "inputMedia": {}
  },
  "appearance": "高角度俯看雾中都市，近处密集建筑在远端逐渐消失；轻微立体错位和 XOR 高低结构叠成连续街区。",
  "mechanism": "用 XOR 规则及重复盒构造城市几何，沿左右眼偏移的射线分别求交。求法线、软阴影与雾，再把两路颜色按立体通道与原点击/视角逻辑组合成最终影像。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7ldBDj)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
