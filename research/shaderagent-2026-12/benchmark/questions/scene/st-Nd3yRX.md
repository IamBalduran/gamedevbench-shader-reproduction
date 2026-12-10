# 细小发光窗格的历史画面重投影

`scene/st-Nd3yRX` · 补全固定渲染阶段 · test

## 需要实现的行为

从原纹理构造网格城市，抖动相机射线并追踪建筑、表面法线与灯光。保存多样本颜色及当前方案使用的相机/历史信息，供最终色调变换。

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
      "file": "../media/79520a3d3a0f4d3caa440802ef4362e99d54e12b1392973e4ea321840970a88a.jpg",
      "vflip": true,
      "filter": "linear",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/95b90082f799f48677b4f206d856ad572f1d178c676269eac6347631d4447258.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 3,
      "pass": "A",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "大量小型建筑和暖光点围绕山坡层叠，画面深处颜色变灰，近处屋顶和亮点仍可辨。多采样应稳定斜边和远方细节。",
  "mechanism": "从原纹理构造网格城市，抖动相机射线并追踪建筑、表面法线与灯光。保存多样本颜色及当前方案使用的相机/历史信息，供最终色调变换。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Nd3yRX)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
