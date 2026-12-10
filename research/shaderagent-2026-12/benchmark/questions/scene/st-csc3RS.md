# 浅水通量、超调抑制与湿干边界

`scene/st-csc3RS` · 补全固定渲染阶段 · test

## 需要实现的行为

接收前一步的浅水状态，按本阶段的离散方向计算网格邻域更新，维护质量/动量与着色所读的状态通道；边界及注入条件要延续前序子步。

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
      "pass": "B",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "固定俯视沙色地形与蓝色浅水，水线沿层层岩岸向右过渡，近岸呈青绿而外侧呈深蓝，水波扰动沿岸反射。",
  "mechanism": "接收前一步的浅水状态，按本阶段的离散方向计算网格邻域更新，维护质量/动量与着色所读的状态通道；边界及注入条件要延续前序子步。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csc3RS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
