# 群集速度场中的彩色丝带与密度聚合

`scene/st-fs3XDM` · 补全固定渲染阶段 · test

## 需要实现的行为

从已有的粒子与汇总网格求邻居的对齐、分离及凝聚方向，更新并限制速度。按冻结阶段期待的布局写回粒子状态，供后续质量重积分。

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
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "pass": "D",
      "frame": "previous",
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "大量红绿蓝青等高饱和群落在黑底上形成旋涡，群落边界相互推动，内部存在细小粒子及流动纹理。",
  "mechanism": "从已有的粒子与汇总网格求邻居的对齐、分离及凝聚方向，更新并限制速度。按冻结阶段期待的布局写回粒子状态，供后续质量重积分。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/fs3XDM)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
