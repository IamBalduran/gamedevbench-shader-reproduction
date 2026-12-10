# Extruded Tron Circuit

`compose/st-dsGcDz` · 从空图实现完整场景 · test

## 需要实现的行为

先生成电路单元及走线的可重复高度图，使同一位置在后续帧取到同一图案。将高度与平面路径挤出为立体线路，用距离场求交、软阴影、环境遮蔽与金属粗糙度着色，叠加局部发光并输出最终透视画面。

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
        "file": "95b90082f799f48677b4f206d856ad572f1d178c676269eac6347631d4447258.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "ef063b8f751db77d2ca4ef8a7f28ba60096e58cc8250b30f32923f99b067c9aa"
        ]
      },
      "texture2": {
        "type": "texture",
        "file": "e6e5631ce1237ae4c05b3563eda686400a401df4548d0f9fad40ecac1659c46c.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "81c28c65b034a4cd924f4254d82d7fe1ba451c8a7c735dc9da73ee782bd885ac"
        ]
      }
    }
  },
  "appearance": "暗色线路板几乎铺满画幅，凸起的圆角走线拐直角弯，金、粉和淡绿的窄亮边沿不同线路发光。线与线之间仍能看见暗色重复单元。",
  "mechanism": "先生成电路单元及走线的可重复高度图，使同一位置在后续帧取到同一图案。将高度与平面路径挤出为立体线路，用距离场求交、软阴影、环境遮蔽与金属粗糙度着色，叠加局部发光并输出最终透视画面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/dsGcDz)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
