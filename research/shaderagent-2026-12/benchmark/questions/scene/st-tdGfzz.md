# 环形表面纹样的保角 UV 映射

`scene/st-tdGfzz` · 补全固定渲染阶段 · test

## 需要实现的行为

从已有键盘状态与周期纹理出发，将旋转环面通过四维变换和逆立体投影映射到视图，求法线和格子颜色，合成背景与物面。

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
      "type": "texture",
      "file": "../media/8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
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
  "appearance": "红、黄、绿、蓝组成的大方格覆盖背景和中央圆环。规则图案绕环弯曲而仍然连续，可用格线检查保角映射的畸变。",
  "mechanism": "从已有键盘状态与周期纹理出发，将旋转环面通过四维变换和逆立体投影映射到视图，求法线和格子颜色，合成背景与物面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/tdGfzz)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
