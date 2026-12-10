# 色散卷积核与 C2 连续水面重建

`scene/st-wl3cDj` · 补全固定渲染阶段 · test

## 需要实现的行为

维护前一帧的高度、速度和可交互状态，按网格边界对扰动进行传播、衰减及注入，输出下游用于重建水面与法线的状态。

## 宿主与输入

冻结其余着色阶段，按完整反馈历史运行并比较最终帧。

## 提交接口

```text
void mainImage(out vec4 color, in vec2 pixel)
```

## 评分

在四组画幅、时钟和交互条件下重放历史，比较最终帧和适用的阶段输出。各检查点评分见校准文件。

## 输入约束与工程细节

```json
{
  "channels": [
    {
      "slot": 0,
      "pass": "A",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "keyboard",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "pass": "B",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "橙粉色水面上出现数处弯曲的同心水纹，亮边与相邻暗边成对传播。波纹叠加过程中保留平滑的静水区域。",
  "mechanism": "维护前一帧的高度、速度和可交互状态，按网格边界对扰动进行传播、衰减及注入，输出下游用于重建水面与法线的状态。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wl3cDj)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
