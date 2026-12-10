# 黑洞引力偏折与旋转拖曳

`native-dev/st-sdjcWm` · 原生函数开发题 · development

## 需要实现的行为

把光线向位于原点的黑洞中心偏折，并施加绕 Y 轴旋转造成的切向位移。以反平方定律控制吸引强度，考虑当前积分步长，维持射线单位长度；极点附近使切向影响逐渐消失。

## 宿主与输入

pos 是步进前相对黑洞中心的世界位置，ray 是向前的单位光线，stepDist 是宿主为这一步选择的长度，invDist 是 1/length(pos)。_Size 为 0.3；原画面的无量纲径向与拖曳强度分别用 0.625 与 0.012 校准。Y 轴为旋转轴。宿主已实现步长选择、光子捕获、旋转盘辐射、星空、相机、多次盘面交会和色调映射。

## 提交接口

```text
void skillAdvancePhoton(inout vec3 pos, inout vec3 ray, float stepDist, float invDist)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "把光线向位于原点的黑洞中心偏折，并施加绕 Y 轴旋转造成的切向位移。以反平方定律控制吸引强度，考虑当前积分步长，维持射线单位长度；极点附近使切向影响逐渐消失。",
  "context": "pos 是步进前相对黑洞中心的世界位置，ray 是向前的单位光线，stepDist 是宿主为这一步选择的长度，invDist 是 1/length(pos)。_Size 为 0.3；原画面的无量纲径向与拖曳强度分别用 0.625 与 0.012 校准。Y 轴为旋转轴。宿主已实现步长选择、光子捕获、旋转盘辐射、星空、相机、多次盘面交会和色调映射。",
  "callSites": [
    "skillAdvancePhoton(pos, ray, stepDist, invDist);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdjcWm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
