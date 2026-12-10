# 邻居传播、速度着色与火星拖尾

`scene/st-7tGcRz` · 补全固定渲染阶段 · test

## 需要实现的行为

根据粒子编号和空间候选，更新粒子状态及分方向的近邻索引；重复编号、距离过大的候选要过滤，并按距离排序后写入约定位置。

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
      "pass": "B",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "pass": "D",
      "frame": "previous",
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
  "appearance": "黑底上数团金白色火花由密集核心向外展开，分成大量极细的分支和粒子轨迹；早期帧稀疏，不能直接从最终团簇初始化。",
  "mechanism": "根据粒子编号和空间候选，更新粒子状态及分方向的近邻索引；重复编号、距离过大的候选要过滤，并按距离排序后写入约定位置。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7tGcRz)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
