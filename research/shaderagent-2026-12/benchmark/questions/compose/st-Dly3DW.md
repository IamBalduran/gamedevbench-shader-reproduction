# Extruded Quadtree Path Tracing

`compose/st-Dly3DW` · 从空图实现完整场景 · test

## 需要实现的行为

生成确定性的多尺度四叉树单元及其挤出高度，使用真实命中距离和表面法线进行多次反射采样。利用给定噪声生成相机抖动，跨帧累积直接/间接光与景深，最后将高动态范围画面映射至显示输出。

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
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "cb49c003b454385aa9975733aff4571c62182ccdda480aaba9a8d250014f00ec.png",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "54ad95664c4e751aa31d449291f1e7af0731fed996b76b663e2fe0a53e118e65"
        ]
      }
    }
  },
  "appearance": "彩色四叉树方块以不同尺度和高度挤出，方块间的阴影与间接颜色相互影响。前后景可失焦，近处仍须识别层层方块。",
  "mechanism": "生成确定性的多尺度四叉树单元及其挤出高度，使用真实命中距离和表面法线进行多次反射采样。利用给定噪声生成相机抖动，跨帧累积直接/间接光与景深，最后将高动态范围画面映射至显示输出。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Dly3DW)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
