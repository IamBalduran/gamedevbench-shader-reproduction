# 多波长组采样与 NEE/MIS 光谱估计

`scene/st-clf3DX` · 补全固定渲染阶段 · test

## 需要实现的行为

对康奈尔盒进行带波长抽样与多重重要性权重的路径追踪。RGB 写与历史混合后的颜色，A 写本次混合权重；相机重置时从当前样本开始。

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
      "type": "cube",
      "files": [
        "../media/585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58.jpg",
        "../media/585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_1.jpg",
        "../media/585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_2.jpg",
        "../media/585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_3.jpg",
        "../media/585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_4.jpg",
        "../media/585f9546c092f53ded45332b343144396c0b2d70d9965f585ebc172080d8aa58_5.jpg"
      ],
      "vflip": false,
      "filter": "mipmap",
      "wrap": "clamp"
    },
    {
      "slot": 3,
      "type": "texture",
      "file": "../media/cbcbb5a6cfb55c36f8f021fbb0e3f69ac96339a39fa85cd96f2017a2192821b5.png",
      "vflip": true,
      "filter": "nearest",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "从开口看入 Cornell 盒，左墙红、右墙绿，顶面中央为亮矩形光源，内部有高低不同的箱体。阴影和墙间颜色反射在连续采样中逐渐稳定。",
  "mechanism": "对康奈尔盒进行带波长抽样与多重重要性权重的路径追踪。RGB 写与历史混合后的颜色，A 写本次混合权重；相机重置时从当前样本开始。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/clf3DX)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
