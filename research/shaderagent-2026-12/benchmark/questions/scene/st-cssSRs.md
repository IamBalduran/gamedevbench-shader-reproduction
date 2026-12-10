# G-buffer 九点采样与 FXAA 的边缘对照

`scene/st-cssSRs` · 补全固定渲染阶段 · test

## 需要实现的行为

将已经模拟的粒子位置、地形遮挡和发光缓冲合成北极夜景；依据键盘状态、采样邻域和深度区分可见星点、萤火和被挡住的粒子。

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
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "pass": "B",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "pass": "D",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 3,
      "type": "keyboard",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "暗蓝山谷下方有黄绿萤光，远山和雪色岩脊在夜空下形成轮廓。发光体只占少量区域，不能抬亮整个背景。",
  "mechanism": "将已经模拟的粒子位置、地形遮挡和发光缓冲合成北极夜景；依据键盘状态、采样邻域和深度区分可见星点、萤火和被挡住的粒子。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/cssSRs)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
