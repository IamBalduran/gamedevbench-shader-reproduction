# 真实光圈位置采样的景深与焦外形状

`scene/st-Dly3DW` · 补全固定渲染阶段 · test

## 需要实现的行为

建立多层挤出四叉树，追踪相机和反弹光线，累计带景深的随机采样。输出保存样本与历史混合信息，供显示阶段读取。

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
      "file": "../media/cb49c003b454385aa9975733aff4571c62182ccdda480aaba9a8d250014f00ec.png",
      "vflip": true,
      "filter": "linear",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "彩色四叉树方块以不同尺度和高度挤出，方块间的阴影与间接颜色相互影响。前后景可失焦，近处仍须识别层层方块。",
  "mechanism": "建立多层挤出四叉树，追踪相机和反弹光线，累计带景深的随机采样。输出保存样本与历史混合信息，供显示阶段读取。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Dly3DW)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
