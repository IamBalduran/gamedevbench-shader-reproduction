# 双平面投影与显式纹理梯度过滤

`scene/st-3ddfDj` · 补全固定渲染阶段 · development

## 需要实现的行为

对程序化大象和地面的距离场求交并计算像素导数。用法线挑选投影贡献最大的两个方向采样提供的纹理，按法线权重混合；结合法线、AO、照明与视角得到完整的大象图像。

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
      "file": "../media/3871e838723dd6b166e490664eead8ec60aedd6b8d95bc8e2fe3f882f0fd90f0.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/79520a3d3a0f4d3caa440802ef4362e99d54e12b1392973e4ea321840970a88a.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "灰褐色大象站在灰色地面上，侧光显示弧面和褶皱。在表面转向的位置纹理应保持连续，避免明显的投影接缝。",
  "mechanism": "对程序化大象和地面的距离场求交并计算像素导数。用法线挑选投影贡献最大的两个方向采样提供的纹理，按法线权重混合；结合法线、AO、照明与视角得到完整的大象图像。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3ddfDj)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
