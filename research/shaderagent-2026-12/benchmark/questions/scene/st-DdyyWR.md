# 录像质感中的色差、边缘卷积与水面原片

`scene/st-DdyyWR` · 补全固定渲染阶段 · test

## 需要实现的行为

以泳池场景的 SDF、灯光和水面求交为基础，计算当前相机的主颜色及缓冲附加量；将历史状态用于稳定后续色调和景深输入。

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
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "昏暗石墙围合水池，拱形门洞透出冷色光，水面靠近镜头处反射墙面和小面积暖色物体。",
  "mechanism": "以泳池场景的 SDF、灯光和水面求交为基础，计算当前相机的主颜色及缓冲附加量；将历史状态用于稳定后续色调和景深输入。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/DdyyWR)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
