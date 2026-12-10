# 最近邻搜索与带记忆的分叉电弧

`scene/st-wlK3Dm` · 补全固定渲染阶段 · test

## 需要实现的行为

读取已经计算的粒子位置、亮度和电弧轨迹，在像素位置用高斯分布渲染电团，结合流场发光，输出黑底上的紫白色放电图。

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
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "pass": "B",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "黑底出现明亮的白紫色电团，电团之间与外圈有细而分叉的紫蓝放电丝；边缘发光较暗，核心接近白色。",
  "mechanism": "读取已经计算的粒子位置、亮度和电弧轨迹，在像素位置用高斯分布渲染电团，结合流场发光，输出黑底上的紫白色放电图。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wlK3Dm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
