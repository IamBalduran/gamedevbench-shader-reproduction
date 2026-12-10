# Shallow Water Equations solver

`compose/st-csc3RS` · 从空图实现完整场景 · test

## 需要实现的行为

读取地形水深，初始化水位与平面动量，在网格中依次传递相邻格的通量并更新下一帧水体状态。干湿边界限制水量输运。由水位梯度、地形与颜色函数生成岸边与水下的最终俯视图。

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
    "inputMedia": {}
  },
  "appearance": "固定俯视沙色地形与蓝色浅水，水线沿层层岩岸向右过渡，近岸呈青绿而外侧呈深蓝，水波扰动沿岸反射。",
  "mechanism": "读取地形水深，初始化水位与平面动量，在网格中依次传递相邻格的通量并更新下一帧水体状态。干湿边界限制水量输运。由水位梯度、地形与颜色函数生成岸边与水下的最终俯视图。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csc3RS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
