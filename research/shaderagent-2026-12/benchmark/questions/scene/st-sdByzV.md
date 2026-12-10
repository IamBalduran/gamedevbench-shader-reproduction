# 弹性反馈位移场驱动的缎面纹理

`scene/st-sdByzV` · 补全固定渲染阶段 · test

## 需要实现的行为

接收已经推进的织物状态，整合相邻采样、形变和历史量，写出后续材质显示用的变形织物纹理；检查褶皱和缝合处的连续性。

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
      "pass": "B",
      "frame": "current",
      "filter": "linear",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "pass": "C",
      "frame": "current",
      "filter": "linear",
      "wrap": "repeat"
    },
    {
      "slot": 3,
      "pass": "D",
      "frame": "previous",
      "filter": "linear",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "中央区域的深色丝缎向外张开，细密织纹与蓝金色方向性高光形成放射状起伏，褶皱边缘有局部缝合感。",
  "mechanism": "接收已经推进的织物状态，整合相邻采样、形变和历史量，写出后续材质显示用的变形织物纹理；检查褶皱和缝合处的连续性。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdByzV)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
