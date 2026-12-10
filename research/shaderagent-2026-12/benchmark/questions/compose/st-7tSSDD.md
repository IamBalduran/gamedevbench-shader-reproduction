# Mountains & Lakes

`compose/st-7tSSDD` · 从空图实现完整场景 · calibration

## 需要实现的行为

在高度网格上建立起伏地形、水量与向相邻单元的流出量，连续更新多方向水流直到聚入低地。将水深叠回地貌，用原相机对切片求交、估计法线，并按高度、水面、岩层和雾呈现完整模型。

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
    "numberOfReferenceBuffers": 4,
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "8979352a182bde7c3c651ba2b2f4e0615de819585cc37b7175bcefbca15a6683.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "2796cc3416a444fc5c29853686a1594ba6cacb2225c00c981a5b3c1a5cab8932"
        ]
      }
    }
  },
  "appearance": "灰背景中悬浮一块倾斜的方形地形切片，绿色植被、灰白岩脊与蓝色湖泊按高程分布，湖面边界需贴合地貌。",
  "mechanism": "在高度网格上建立起伏地形、水量与向相邻单元的流出量，连续更新多方向水流直到聚入低地。将水深叠回地貌，用原相机对切片求交、估计法线，并按高度、水面、岩层和雾呈现完整模型。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/7tSSDD)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
