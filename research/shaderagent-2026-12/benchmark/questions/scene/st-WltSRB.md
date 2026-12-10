# ACES 工作空间、显示变换与高亮色相

`scene/st-WltSRB` · 补全固定渲染阶段 · test

## 需要实现的行为

读取已渲染的场景 RGB，在工作色域、曝光、ACES 映射和输出传递函数之间完成转换；依当前模式显示球、地面和阴影的颜色。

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
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "黑色背景中一枚绿球位于红蓝相邻平面上。比较球面亮部、蓝紫阴影交界以及高饱和颜色过渡。",
  "mechanism": "读取已渲染的场景 RGB，在工作色域、曝光、ACES 映射和输出传递函数之间完成转换；依当前模式显示球、地面和阴影的颜色。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/WltSRB)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
