# Urban Smog

`compose/st-NsdGDN` · 从空图实现完整场景 · calibration

## 需要实现的行为

沿城市边界建立大楼、街道及运动对象，追踪相机射线取得最近几何。生成窗格和多尺度表面细节，将距离相关烟雾、天空及照明合成，保留远近建筑之间的层次。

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
    "numberOfReferenceBuffers": 0,
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "高层建筑群沿街道向远处排列，前景暗立面与中景塔楼逐层没入灰蓝雾。天空亮度与楼间距离共同决定能见度。",
  "mechanism": "沿城市边界建立大楼、街道及运动对象，追踪相机射线取得最近几何。生成窗格和多尺度表面细节，将距离相关烟雾、天空及照明合成，保留远近建筑之间的层次。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/NsdGDN)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
