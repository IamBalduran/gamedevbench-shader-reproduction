# 分离求和 IBL 的 BRDF LUT 积分

`scene/st-lscBW4` · 补全固定渲染阶段 · test

## 需要实现的行为

输入为像素 UV、分辨率和上一帧自身输出。按粗糙度与视角余弦积分分裂 BRDF，RG 写两项积分系数，B=0、A=1；左下首像素保存分辨率以判断是否复用历史。

## 宿主与输入

只评分 Buffer B 的 RGBA32F 积分查找表。最终显示采用替代环境贴图，仅提供构图参考。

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
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "给定怀表几何与环境贴图，源码用 Hammersley/GGX 重要性采样积分 BRDF，再以 LUT 和环境采样合成反射。与同模型的怀表 RT 分开，只保留基于预积分的高效 IBL 机制；旧表金属图提供材质层次外观，但不是完整物理参考。",
  "mechanism": "输入为像素 UV、分辨率和上一帧自身输出。按粗糙度与视角余弦积分分裂 BRDF，RG 写两项积分系数，B=0、A=1；左下首像素保存分辨率以判断是否复用历史。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/lscBW4)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
