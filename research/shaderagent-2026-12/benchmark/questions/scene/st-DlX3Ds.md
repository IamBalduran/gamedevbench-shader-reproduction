# 邻接约束驱动的瓦片纹样生成

`scene/st-DlX3Ds` · 补全固定渲染阶段 · test

## 需要实现的行为

按现有的邻接状态与旋转约束为网格挑选可拼合的绳结单元，写回单元拓扑与朝向；下游根据这些索引生成木雕外观。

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
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "pass": "B",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "斜看棕色木雕表面，交错绳结在浅木色凸边与深褐凹槽之间反复穿越，重复图案随透视向远端缩小。",
  "mechanism": "按现有的邻接状态与旋转约束为网格挑选可拼合的绳结单元，写回单元拓扑与朝向；下游根据这些索引生成木雕外观。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/DlX3Ds)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
