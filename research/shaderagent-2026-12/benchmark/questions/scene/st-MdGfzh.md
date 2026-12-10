# 云层深度重投影与独立历史缓存

`scene/st-MdGfzh` · 补全固定渲染阶段 · test

## 需要实现的行为

读取已经生成的地形、噪声与相机状态，积分体积云的密度、遮光、相位和透射。对可复用像素做历史重投影；分辨率或相机输入变化时刷新云的取样。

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
    },
    {
      "slot": 1,
      "pass": "D",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "pass": "C",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 3,
      "pass": "B",
      "frame": "current",
      "filter": "linear",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "近处暗石和白雪棱脊遮住远方多层山峰，左侧留出较暗的前景，天空有淡蓝和白云，远峰的反差比近峰低。",
  "mechanism": "读取已经生成的地形、噪声与相机状态，积分体积云的密度、遮光、相位和透射。对可复用像素做历史重投影；分辨率或相机输入变化时刷新云的取样。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MdGfzh)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
