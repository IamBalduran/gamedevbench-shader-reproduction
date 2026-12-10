# 从 SPH 密度梯度恢复管道中流体的高光边界

`scene/st-sdVfzy` · 补全固定渲染阶段 · test

## 需要实现的行为

维护阀门粒子的候选及真实运动，执行邻域搜索、排斥和阀壁碰撞，把位置/速度与候选索引写入约定单元以供后续光栅化。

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
      "slot": 3,
      "pass": "C",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "横向视图展示串联的 Tesla 阀通道，右侧有红色粒子或流体储区。流动在分岔处改变方向，通道外的边界保持清晰。",
  "mechanism": "维护阀门粒子的候选及真实运动，执行邻域搜索、排斥和阀壁碰撞，把位置/速度与候选索引写入约定单元以供后续光栅化。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdVfzy)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
