# Tokyo

`compose/st-Xtf3zn` · 从空图实现完整场景 · test

## 需要实现的行为

用距离场建立街道、车辆和两侧建筑，为移动相机求交并计算表面法线。程序化分布灯牌和发光窗格，以遮挡、路面反射与距离衰减合成完整夜间街景。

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
  "appearance": "夜色城市街道中，路面和建筑上反射细长的白色灯牌与远处灯点。前后几组垂直几何和道路消失点应对齐。",
  "mechanism": "用距离场建立街道、车辆和两侧建筑，为移动相机求交并计算表面法线。程序化分布灯牌和发光窗格，以遮挡、路面反射与距离衰减合成完整夜间街景。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Xtf3zn)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
