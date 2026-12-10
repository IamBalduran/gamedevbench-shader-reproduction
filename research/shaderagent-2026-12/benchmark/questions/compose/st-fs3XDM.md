# Fluidic Boids

`compose/st-fs3XDM` · 从空图实现完整场景 · test

## 需要实现的行为

存储各流体群落粒子的位置和速度，按邻近单元估计方向与密度，通过重积分在网格间转移质量和粒子状态。连续推进群体相互作用，最后把群落方向和密度着色为彩色旋动图案。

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
  "appearance": "大量红绿蓝青等高饱和群落在黑底上形成旋涡，群落边界相互推动，内部存在细小粒子及流动纹理。",
  "mechanism": "存储各流体群落粒子的位置和速度，按邻近单元估计方向与密度，通过重积分在网格间转移质量和粒子状态。连续推进群体相互作用，最后把群落方向和密度着色为彩色旋动图案。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/fs3XDM)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
