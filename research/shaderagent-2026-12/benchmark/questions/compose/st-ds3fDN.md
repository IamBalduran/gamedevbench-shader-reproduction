# Skinbox

`compose/st-ds3fDN` · 从空图实现完整场景 · calibration

## 需要实现的行为

生成带孔的皮肤材质实体及承托圆盘，求解相交、表面法线与可见性。混合粗糙镜面、直接面光和组织内部散射，按像素跨帧积累样本，最后对积累结果执行 ACES 色调映射。

## 宿主与输入

自行提交 scene.json 和全部着色器；题目提供媒体、公开参考帧与空图。

## 提交接口

```text
GLSL ES 3.00, mainImage(out vec4,in vec2), user-provided full-screen vertex shader
```

## 评分

在四组画幅、时钟和交互条件下重放历史，比较最终帧和适用的阶段输出。各检查点评分见校准文件。

## 输入约束与工程细节

```json
{
  "requirements": {
    "inputABI": "GLSL ES 3.00, mainImage(out vec4,in vec2), user-provided full-screen vertex shader",
    "numberOfReferenceBuffers": 1,
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "灰蓝背景上有一块浅棕、带圆孔的软组织立方体，放在暗色圆盘上。薄边透暖光，孔内明显较暗，粗糙高光弱于直接透射处。",
  "mechanism": "生成带孔的皮肤材质实体及承托圆盘，求解相交、表面法线与可见性。混合粗糙镜面、直接面光和组织内部散射，按像素跨帧积累样本，最后对积累结果执行 ACES 色调映射。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ds3fDN)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
