# 一维前缀和与逐扫描线的大半径散景

`scene/st-7dGSR3` · 补全固定渲染阶段 · test

## 需要实现的行为

由源输入初始化每条扫描线；后续帧按二的幂次扩大访问步距，累加本像素左侧有效的历史部分和，输出 RGBA 前缀表供后面的区间散焦使用。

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
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/e6e5631ce1237ae4c05b3563eda686400a401df4548d0f9fad40ecac1659c46c.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "type": "texture",
      "file": "../media/8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "弯曲的城市街道和建筑构成背景照片，不同深度的光点与建筑边缘受到横向散焦；仍可认出道路中心和两侧立面。",
  "mechanism": "由源输入初始化每条扫描线；后续帧按二的幂次扩大访问步距，累加本像素左侧有效的历史部分和，输出 RGBA 前缀表供后面的区间散焦使用。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7dGSR3)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
