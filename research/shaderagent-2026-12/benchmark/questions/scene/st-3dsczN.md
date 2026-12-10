# 用八个邻近亮点解析累加光圈覆盖

`scene/st-3dsczN` · 补全固定渲染阶段 · test

## 需要实现的行为

在指定有效纹理区域更新每层 Voronoi 的最近粒子候选，使用当前粒子位置和上一轮邻接关系，按距离插入、排序并保存索引状态；其余区域保持原丢弃行为。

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
      "pass": "B",
      "frame": "previous",
      "filter": "nearest",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "pass": "A",
      "frame": "current",
      "filter": "nearest",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "大大小小的圆形光斑交叠占满画面，青绿、乳白和少量淡粉光点分布在前后不同焦距；部分点有清楚圆边，另一些已散成柔光。",
  "mechanism": "在指定有效纹理区域更新每层 Voronoi 的最近粒子候选，使用当前粒子位置和上一轮邻接关系，按距离插入、排序并保存索引状态；其余区域保持原丢弃行为。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3dsczN)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
