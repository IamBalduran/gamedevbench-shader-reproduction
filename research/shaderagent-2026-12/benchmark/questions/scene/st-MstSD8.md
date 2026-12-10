# 在着色时抖动快门时间合成爆尘

`scene/st-MstSD8` · 补全固定渲染阶段 · test

## 需要实现的行为

读取已有大厅深度和提供的纹理，计算地面、柱列、破损区域和碎屑的可见着色、遮挡和反射，再加暗角及片段开场变化，输出完整大厅主图。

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
      "file": "../media/f735bee5b64ef98879dc618b016ecf7939a5756040c2cde21ccb15e69a6e1cfb.png",
      "vflip": true,
      "filter": "linear",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/fb918796edc3d2221218db0811e240e72e340350008338b0c07a52bd353666a6.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "type": "texture",
      "file": "../media/92d7758c402f0927011ca8d0a7e40251439fba3a1dac26f5b8b62026323501aa.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 3,
      "pass": "A",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "相机沿绿色老式大厅的中轴线观察，柱廊与地板向消失点收束。亮顶灯、石材反射和随时间变化的碎屑共同构成画面。",
  "mechanism": "读取已有大厅深度和提供的纹理，计算地面、柱列、破损区域和碎屑的可见着色、遮挡和反射，再加暗角及片段开场变化，输出完整大厅主图。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MstSD8)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
