#  Impossible Aperiodic Tilings

`compose/st-wsKBW1` · 从空图实现完整场景 · calibration

## 需要实现的行为

用多组相交网格通过 de Bruijn 变换确定每个像素所属的非周期菱形。求顶点、匹配边与相邻瓦片的穿越关系，绘制轮廓、彩色内面与重复嵌套结构。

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
  "appearance": "多边形瓦片密铺平面，每片边缘有深色轮廓，中心有颜色不同的多边形小窗。杂色分布应保留紧密咬合的结构。",
  "mechanism": "用多组相交网格通过 de Bruijn 变换确定每个像素所属的非周期菱形。求顶点、匹配边与相邻瓦片的穿越关系，绘制轮廓、彩色内面与重复嵌套结构。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wsKBW1)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
