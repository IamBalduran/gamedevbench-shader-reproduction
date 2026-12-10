# Multisample Raycaster

`compose/st-Nd3yRX` · 从空图实现完整场景 · test

## 需要实现的行为

按透视光线对重复网格中的城市几何求交，结合两张纹理与近远光照获得建筑和亮点。对亚像素光线做多样本随机采样并跨帧累计，最后压缩亮度，保持远方小几何的覆盖。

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
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "79520a3d3a0f4d3caa440802ef4362e99d54e12b1392973e4ea321840970a88a.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "f25103e7028fa98cbc3054e53576ff17f277fd2409b9e45912316641dbfd5d1f"
        ]
      },
      "texture2": {
        "type": "texture",
        "file": "95b90082f799f48677b4f206d856ad572f1d178c676269eac6347631d4447258.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "ef063b8f751db77d2ca4ef8a7f28ba60096e58cc8250b30f32923f99b067c9aa"
        ]
      }
    }
  },
  "appearance": "大量小型建筑和暖光点围绕山坡层叠，画面深处颜色变灰，近处屋顶和亮点仍可辨。多采样应稳定斜边和远方细节。",
  "mechanism": "按透视光线对重复网格中的城市几何求交，结合两张纹理与近远光照获得建筑和亮点。对亚像素光线做多样本随机采样并跨帧累计，最后压缩亮度，保持远方小几何的覆盖。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Nd3yRX)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
