# Lightning flow

`compose/st-wlK3Dm` · 从空图实现完整场景 · test

## 需要实现的行为

随时间从电团与周围候选中推进电弧位置，计算线段到放电脉络的距离与尾迹。交替更新两组粒子/线迹缓冲，让旧能量衰减、分支继续扩散，最终将核心与外部电丝的强度映到紫蓝和白色。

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
  "appearance": "黑底出现明亮的白紫色电团，电团之间与外圈有细而分叉的紫蓝放电丝；边缘发光较暗，核心接近白色。",
  "mechanism": "随时间从电团与周围候选中推进电弧位置，计算线段到放电脉络的距离与尾迹。交替更新两组粒子/线迹缓冲，让旧能量衰减、分支继续扩散，最终将核心与外部电丝的强度映到紫蓝和白色。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wlK3Dm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
