# Spark Phoenix 2

`compose/st-7tGcRz` · 从空图实现完整场景 · test

## 需要实现的行为

在凤凰轮廓与边界条件下产生和更新粒子；保存邻居候选并以局部搜索推进火花。按世界到屏幕映射、粒子温度和线段距离栅格化火焰轨迹，再用历史余辉持续积累、衰减并合成整个羽流。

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
  "appearance": "黑底上数团金白色火花由密集核心向外展开，分成大量极细的分支和粒子轨迹；早期帧稀疏，不能直接从最终团簇初始化。",
  "mechanism": "在凤凰轮廓与边界条件下产生和更新粒子；保存邻居候选并以局部搜索推进火花。按世界到屏幕映射、粒子温度和线段距离栅格化火焰轨迹，再用历史余辉持续积累、衰减并合成整个羽流。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7tGcRz)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
