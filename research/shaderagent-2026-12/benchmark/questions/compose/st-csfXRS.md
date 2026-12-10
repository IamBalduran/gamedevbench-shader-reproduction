# Aniso BDRF Simulated Microfacets

`compose/st-csfXRS` · 从空图实现完整场景 · development

## 需要实现的行为

建立椭球/地面的相机交点，根据各向异性微表面的方向分布随机采样反射，以提供的噪声与纹理控制样本。将每帧估计合入辐射累积，最终呈现收敛过程与蓝色拉长高光。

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
        "file": "bd6464771e47eed832c5eb2cd85cdc0bfc697786b903bfd30f890f9d4fc36657.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "dfb04d6ffc4256cd152110421f44a2b8106c1a56e054a735e838708c9a2cfd45"
        ]
      },
      "texture2": {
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
  "appearance": "深色背景上的蓝色斜椭球向一侧倾斜，反射高光沿表面方向被拉长。蓝色基底与亮斑边界随粗糙度和采样变化。",
  "mechanism": "建立椭球/地面的相机交点，根据各向异性微表面的方向分布随机采样反射，以提供的噪声与纹理控制样本。将每帧估计合入辐射累积，最终呈现收敛过程与蓝色拉长高光。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csfXRS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
