# 空间变化的传播速度生成分叉波纹

`scene/st-mdSfWh` · 补全固定渲染阶段 · test

## 需要实现的行为

从既有分枝流场读高度和梯度，生成法线、遮蔽、阴影和颜色。最终输出由核心渐变到纤细外围分枝的有色图案。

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
      "slot": 3,
      "type": "keyboard",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "暗色背景上的核心由蓝紫色变到红、黄、绿，向外分出细密的枝状流痕。细枝的路径随模拟历史形成。",
  "mechanism": "从既有分枝流场读高度和梯度，生成法线、遮蔽、阴影和颜色。最终输出由核心渐变到纤细外围分枝的有色图案。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mdSfWh)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
