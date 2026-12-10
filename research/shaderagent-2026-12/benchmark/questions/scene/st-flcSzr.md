# Gaussian 质量重沉积与高速反向回溯

`scene/st-flcSzr` · 补全固定渲染阶段 · test

## 需要实现的行为

读取既有粒子/速度/密度及键盘状态，将当前显示模式映到显示色。需要材质模式时，采样环境立方体和折射方向，处理流体边界与界面。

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
      "type": "cube",
      "files": [
        "../media/0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785.png",
        "../media/0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_1.png",
        "../media/0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_2.png",
        "../media/0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_3.png",
        "../media/0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_4.png",
        "../media/0681c014f6c88c356cf9c0394ffe015acc94ec1474924855f45d22c3e70b5785_5.png"
      ],
      "vflip": false,
      "filter": "mipmap",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "pass": "A",
      "frame": "current",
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
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "浅蓝背景中出现红黄高能区，红色中心与黄边卷成上下相对的涡旋，起始分界随流体输运卷曲。",
  "mechanism": "读取既有粒子/速度/密度及键盘状态，将当前显示模式映到显示色。需要材质模式时，采样环境立方体和折射方向，处理流体边界与界面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/flcSzr)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
