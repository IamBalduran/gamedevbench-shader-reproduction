# 双组分反应扩散的参数与稳定性

`scene/st-ts3cD7` · 补全固定渲染阶段 · calibration

## 需要实现的行为

读取已经演化的 Gray–Scott 浓度与控制状态，从中恢复等值表面、法线与颜色，并绘制界面边框、数值及控制器。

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
      "pass": "D",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "深色界面中心的绿黄反应平面出现连通带和圆角斑块，侧边有竖向参数控件。连续帧应使斑纹扩散而保留界面。",
  "mechanism": "读取已经演化的 Gray–Scott 浓度与控制状态，从中恢复等值表面、法线与颜色，并绘制界面边框、数值及控制器。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ts3cD7)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
