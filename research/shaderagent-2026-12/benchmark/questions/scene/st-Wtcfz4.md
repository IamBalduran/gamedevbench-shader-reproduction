# 对数光谱编码下的颜料混色

`scene/st-Wtcfz4` · 补全固定渲染阶段 · test

## 需要实现的行为

依据给定的颜料/运行状态平流这一组打包的光谱通道，在笔迹或初始颜料处更新浓度。保存可供其余光谱阶段解码和合成的状态。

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
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "pass": "B",
      "frame": "previous",
      "filter": "nearest",
      "wrap": "repeat"
    },
    {
      "slot": 3,
      "pass": "D",
      "frame": "previous",
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "多股青、蓝、紫和米色颜料在画面中扭曲相交。不同混合区域要保留综合色，而边界仍有颜料脉络。",
  "mechanism": "依据给定的颜料/运行状态平流这一组打包的光谱通道，在笔迹或初始颜料处更新浓度。保存可供其余光谱阶段解码和合成的状态。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Wtcfz4)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
