# 龙卷风漏斗与地面尘幕的体积遮挡

`scene/st-sdGGDR` · 补全固定渲染阶段 · development

## 需要实现的行为

沿视线积分风暴云、漏斗和贴地云，生成原相机下带历史更新的主颜色。后续泛光与多尺度滤波将读取该缓冲。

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
      "file": "../media/f735bee5b64ef98879dc618b016ecf7939a5756040c2cde21ccb15e69a6e1cfb.png",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "黑白风暴云横跨天空，画面中央下方的细长漏斗落向暗色地平线。云带要有体积和不均匀的密度。",
  "mechanism": "沿视线积分风暴云、漏斗和贴地云，生成原相机下带历史更新的主颜色。后续泛光与多尺度滤波将读取该缓冲。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdGGDR)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
