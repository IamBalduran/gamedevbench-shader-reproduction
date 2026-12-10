# Biplanar mapping - demo

`compose/st-3ddfDj` · 从空图实现完整场景 · development

## 需要实现的行为

对程序化大象和地面的距离场求交并计算像素导数。用法线挑选投影贡献最大的两个方向采样提供的纹理，按法线权重混合；结合法线、AO、照明与视角得到完整的大象图像。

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
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "3871e838723dd6b166e490664eead8ec60aedd6b8d95bc8e2fe3f882f0fd90f0.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "bed7695d29359368b2f50df1401fc79424217d45cea03047f137f1ac30254e23"
        ]
      },
      "texture2": {
        "type": "texture",
        "file": "79520a3d3a0f4d3caa440802ef4362e99d54e12b1392973e4ea321840970a88a.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "f25103e7028fa98cbc3054e53576ff17f277fd2409b9e45912316641dbfd5d1f"
        ]
      }
    }
  },
  "appearance": "灰褐色大象站在灰色地面上，侧光显示弧面和褶皱。在表面转向的位置纹理应保持连续，避免明显的投影接缝。",
  "mechanism": "对程序化大象和地面的距离场求交并计算像素导数。用法线挑选投影贡献最大的两个方向采样提供的纹理，按法线权重混合；结合法线、AO、照明与视角得到完整的大象图像。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3ddfDj)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
