# APIC Reintegration tracking

`compose/st-wtKBDD` · 从空图实现完整场景 · test

## 需要实现的行为

初始化粒子、质量、速度与仿射速度分量，执行粒子到网格、压力/边界约束以及网格到粒子的转移，并用重积分维持连续覆盖。按速度方向和密度输出流体视图，观察碰壁与再分布。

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
    "inputMedia": {}
  },
  "appearance": "流体/粒子箱内的速度场以青绿、白和蓝色高能区表示，密度聚集在边界和自由表面，随粒子与网格交换出现方向变化。",
  "mechanism": "初始化粒子、质量、速度与仿射速度分量，执行粒子到网格、压力/边界约束以及网格到粒子的转移，并用重积分维持连续覆盖。按速度方向和密度输出流体视图，观察碰壁与再分布。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wtKBDD)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
