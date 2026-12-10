# 反馈随机游走生成连通电路掩码

`scene/st-dsGcDz` · 补全固定渲染阶段 · test

## 需要实现的行为

使用既有电路高度缓冲和两路纹理，对挤出线路照相机射线求交。恢复边缘、发光、软阴影及金属材质的最终显示色。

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
      "type": "texture",
      "file": "../media/95b90082f799f48677b4f206d856ad572f1d178c676269eac6347631d4447258.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "type": "texture",
      "file": "../media/e6e5631ce1237ae4c05b3563eda686400a401df4548d0f9fad40ecac1659c46c.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "暗色线路板几乎铺满画幅，凸起的圆角走线拐直角弯，金、粉和淡绿的窄亮边沿不同线路发光。线与线之间仍能看见暗色重复单元。",
  "mechanism": "使用既有电路高度缓冲和两路纹理，对挤出线路照相机射线求交。恢复边缘、发光、软阴影及金属材质的最终显示色。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/dsGcDz)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
