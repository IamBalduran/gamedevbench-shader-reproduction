# 波长相关玻璃折射与 Fresnel 分支采样

`scene/st-7sKGWG` · 补全固定渲染阶段 · test

## 需要实现的行为

采样玻璃的 Fresnel 反射和折射环境，输出渐进辐射 RGB。Alpha 保存采样计数与当前形态的编码；切换形态或拖动时重新积累。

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
      "slot": 1,
      "type": "texture",
      "file": "../media/cb49c003b454385aa9975733aff4571c62182ccdda480aaba9a8d250014f00ec.png",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "pass": "A",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "通透的不规则玻璃体漂在虚化的棕金色环境中。高光、内部多次折返和轮廓折射应随采样积累变稳定。",
  "mechanism": "采样玻璃的 Fresnel 反射和折射环境，输出渐进辐射 RGB。Alpha 保存采样计数与当前形态的编码；切换形态或拖动时重新积累。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7sKGWG)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
