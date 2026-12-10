# 星云密度、散射反照率与消光的分离

`scene/st-Ws3yzH` · 补全固定渲染阶段 · calibration

## 需要实现的行为

依照既有状态与输入星图，生成相机光线，在星云体积内积分密度、发光和透射；合成深空背景与星点。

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
      "file": "../media/3083c722c0c738cad0f468383167a0d246f91af2bfa373e9c5c094fb8c8413e0.png",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "暗宇宙背景上悬着一团玫红和紫色星云，中心发亮，向外分成细丝及疏松尘埃，背景有微弱星点。",
  "mechanism": "依照既有状态与输入星图，生成相机光线，在星云体积内积分密度、发光和透射；合成深空背景与星点。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Ws3yzH)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
