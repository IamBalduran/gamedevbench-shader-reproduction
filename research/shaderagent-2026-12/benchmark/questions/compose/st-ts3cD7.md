# Gray-Scott Explorer v4

`compose/st-ts3cD7` · 从空图实现完整场景 · calibration

## 需要实现的行为

初始化两种反应物浓度，按 Gray–Scott 扩散、反应、供给/移除项做每帧多次离散更新。将浓度场转成表面和颜色，同时渲染边框及交互控件，使图案对当前参数与历史敏感。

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
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "深色界面中心的绿黄反应平面出现连通带和圆角斑块，侧边有竖向参数控件。连续帧应使斑纹扩散而保留界面。",
  "mechanism": "初始化两种反应物浓度，按 Gray–Scott 扩散、反应、供给/移除项做每帧多次离散更新。将浓度场转成表面和颜色，同时渲染边框及交互控件，使图案对当前参数与历史敏感。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ts3cD7)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
