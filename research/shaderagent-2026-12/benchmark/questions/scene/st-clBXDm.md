# 可分离泊松卷积的压力投影

`scene/st-clBXDm` · 补全固定渲染阶段 · test

## 需要实现的行为

对已经过压力投影的速度/染料场回溯平流并限制插值过冲，加入左侧固定驱动力与横向条带染料，在圆形障碍内抑制速度。从相邻平流结果计算散度；输出 XY 速度、Z 散度、W 染料浓度。下游 C/D 承担 Poisson 卷积。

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
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "黑底上的浅青色细线流束卷进几个涡心，线条在涡心外拉长并随历史输运；大部分没有流体标记的位置保持黑色。",
  "mechanism": "对已经过压力投影的速度/染料场回溯平流并限制插值过冲，加入左侧固定驱动力与横向条带染料，在圆形障碍内抑制速度。从相邻平流结果计算散度；输出 XY 速度、Z 散度、W 染料浓度。下游 C/D 承担 Poisson 卷积。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/clBXDm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
