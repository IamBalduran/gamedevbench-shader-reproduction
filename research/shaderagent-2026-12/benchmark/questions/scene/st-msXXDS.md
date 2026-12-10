# 四波长大气 LUT 与多散射近似

`scene/st-msXXDS` · 补全固定渲染阶段 · test

## 需要实现的行为

依据给定的透射率表确定大气及地表交段，对视线方向积分分子/气溶胶散射与透射，输出供最终天空投影查询的散射查找数据。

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
  "appearance": "从蓝天向亮色地平线再过渡到较暗的地面，太阳方向形成宽而柔的亮区。观察时刻变化应改变散射而保留大气层次。",
  "mechanism": "依据给定的透射率表确定大气及地表交段，对视线方向积分分子/气溶胶散射与透射，输出供最终天空投影查询的散射查找数据。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/msXXDS)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
