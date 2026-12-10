# 深度域半球采样的标量环境遮挡

`scene/st-mtd3R7` · 补全固定渲染阶段 · development

## 需要实现的行为

从前级场景缓冲提取表面深度与法线，生成半球样本并投到相邻像素。比较采样深度和距离权重以估计遮蔽，输出给最终合成。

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
      "filter": "nearest",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "白色平面上叠置浅灰箱体，暗背景衬托几何边缘。接地处、盒体交线和窄缝应出现局部灰色环境遮蔽。",
  "mechanism": "从前级场景缓冲提取表面深度与法线，生成半球样本并投到相邻像素。比较采样深度和距离权重以估计遮蔽，输出给最终合成。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mtd3R7)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
