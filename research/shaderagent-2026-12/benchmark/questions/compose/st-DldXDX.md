# Sunrise on saturn

`compose/st-DldXDX` · 从空图实现完整场景 · test

## 需要实现的行为

对每条光线判断星球球面、环平面和天空的先后遮挡，按环带位置、太阳方向与透射塑造日出。处理亮区的模糊与历史混合，做最终的亮度压缩并显示随时间变化的星球轮廓。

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
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "暗色行星轮廓覆盖下部，金黄色日光从左下边缘探出。多条明暗细带沿行星环斜向弯曲，不同环带半径有不同透射。",
  "mechanism": "对每条光线判断星球球面、环平面和天空的先后遮挡，按环带位置、太阳方向与透射塑造日出。处理亮区的模糊与历史混合，做最终的亮度压缩并显示随时间变化的星球轮廓。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/DldXDX)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
