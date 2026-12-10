# 仿射速度在粒子和网格间的往返传递

`scene/st-wtKBDD` · 补全固定渲染阶段 · test

## 需要实现的行为

从已经执行的 APIC 更新读取粒子/网格数据，依据覆盖、质量和仿射速度重建像素处的密度与速度方向，转为最终彩色流体图。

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
  "appearance": "流体/粒子箱内的速度场以青绿、白和蓝色高能区表示，密度聚集在边界和自由表面，随粒子与网格交换出现方向变化。",
  "mechanism": "从已经执行的 APIC 更新读取粒子/网格数据，依据覆盖、质量和仿射速度重建像素处的密度与速度方向，转为最终彩色流体图。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wtKBDD)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
