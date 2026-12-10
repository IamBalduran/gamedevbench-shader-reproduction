# 空气—玻璃—水界面的介质切换与全内反射

`scene/st-3tfcRS` · 补全固定渲染阶段 · development

## 需要实现的行为

读取反馈相机/交互状态与环境图，为每个像素追踪玻璃与液面，输出未展示处理的主颜色；在预留状态像素写入下一帧相机与输入状态。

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
      "filter": "nearest",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "cube",
      "files": [
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_1.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_2.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_3.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_4.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_5.jpg"
      ],
      "vflip": false,
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "type": "keyboard",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "玻璃与淡紫色液体占据主体，背景暖棕色室内环境在容器后失去焦点；表面高光、液面和层间折射应产生相对位移。",
  "mechanism": "读取反馈相机/交互状态与环境图，为每个像素追踪玻璃与液面，输出未展示处理的主颜色；在预留状态像素写入下一帧相机与输入状态。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3tfcRS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
