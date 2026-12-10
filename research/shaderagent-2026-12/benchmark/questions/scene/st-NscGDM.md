# 四个折射候选的高斯焦散重建与时间累积

`scene/st-NscGDM` · 补全固定渲染阶段 · calibration

## 需要实现的行为

以当前光子或粒子位置和旧的近邻索引为输入，更新候选距离与排序，把最接近的若干编号写进 RGBA 供下一阶段栅格化焦散。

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
      "filter": "nearest",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "pass": "B",
      "frame": "previous",
      "filter": "nearest",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "画幅由蓝色水底焦散铺满，亮线随水面变化聚焦和分裂，局部形成尖锐交点，暗色底面仍可见。",
  "mechanism": "以当前光子或粒子位置和旧的近邻索引为输入，更新候选距离与排序，把最接近的若干编号写进 RGBA 供下一阶段栅格化焦散。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/NscGDM)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
