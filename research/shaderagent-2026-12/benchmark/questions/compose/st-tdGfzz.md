# Conformal Torus Texture Map

`compose/st-tdGfzz` · 从空图实现完整场景 · test

## 需要实现的行为

维护旋转及键盘控制的设置，通过逆立体投影与四维变换构造环面。对相机射线和环面求交，将周期坐标映到给定彩色格子纹理，再处理法线和背景，使图案随视角和时间连续展开。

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
      "keyboard1": {
        "type": "keyboard"
      },
      "texture1": {
        "type": "texture",
        "file": "8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "40b3ec5c9dd4ccb1558c5dc27eb5ce9b3fd458dc01dff52eda5071e7d0cd528a"
        ]
      }
    }
  },
  "appearance": "红、黄、绿、蓝组成的大方格覆盖背景和中央圆环。规则图案绕环弯曲而仍然连续，可用格线检查保角映射的畸变。",
  "mechanism": "维护旋转及键盘控制的设置，通过逆立体投影与四维变换构造环面。对相机射线和环面求交，将周期坐标映到给定彩色格子纹理，再处理法线和背景，使图案随视角和时间连续展开。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/tdGfzz)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
