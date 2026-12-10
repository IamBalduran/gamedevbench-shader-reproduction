# 地形四向出流与洼地蓄水

`scene/st-7tSSDD` · 补全固定渲染阶段 · calibration

## 需要实现的行为

从已经生成的地形、水深及外部纹理开始，按视角对地形切片求交，着色水、岩面和地下剖面；叠加雾、暗角及显示变换。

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
      "pass": "C",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/8979352a182bde7c3c651ba2b2f4e0615de819585cc37b7175bcefbca15a6683.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "灰背景中悬浮一块倾斜的方形地形切片，绿色植被、灰白岩脊与蓝色湖泊按高程分布，湖面边界需贴合地貌。",
  "mechanism": "从已经生成的地形、水深及外部纹理开始，按视角对地形切片求交，着色水、岩面和地下剖面；叠加雾、暗角及显示变换。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7tSSDD)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
