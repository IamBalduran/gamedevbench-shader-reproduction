# Stable fluids poisson filter

`compose/st-clBXDm` · 从空图实现完整场景 · test

## 需要实现的行为

从零流场起步，在左侧固定矩形施加向右的力，在左边界周期注入染料，并在圆形障碍处约束速度。回溯平流速度和染料，限制高阶插值的过冲，从邻点速度计算散度。用横纵可分离的 Poisson 滤波与历史压力求压，再把压力梯度投影回速度。最终显示青绿色染料随障碍形成的涡流；连续更新每一帧。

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
  "appearance": "黑底上的浅青色细线流束卷进几个涡心，线条在涡心外拉长并随历史输运；大部分没有流体标记的位置保持黑色。",
  "mechanism": "从零流场起步，在左侧固定矩形施加向右的力，在左边界周期注入染料，并在圆形障碍处约束速度。回溯平流速度和染料，限制高阶插值的过冲，从邻点速度计算散度。用横纵可分离的 Poisson 滤波与历史压力求压，再把压力梯度投影回速度。最终显示青绿色染料随障碍形成的涡流；连续更新每一帧。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/clBXDm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
