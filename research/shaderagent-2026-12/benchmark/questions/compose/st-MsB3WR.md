# Misty Lake

`compose/st-MsB3WR` · 从空图实现完整场景 · test

## 需要实现的行为

生成相机、湖面与远山交点，沿视线穿过山体和体积云，按水面波动重取反射光线。结合三张输入纹理与距离雾，从天空到前景输出连续的景深、倒影和晨雾。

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
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "f735bee5b64ef98879dc618b016ecf7939a5756040c2cde21ccb15e69a6e1cfb.png",
        "size": [
          256,
          256
        ],
        "sha256": [
          "e59217a8eecc2e90bfbe7bb163dfcdd90de155bb35e4e904484ede91b8c0f36d"
        ]
      },
      "texture2": {
        "type": "texture",
        "file": "52d2a8f514c4fd2d9866587f4d7b2a5bfa1a11a0e772077d7682deb8b3b517e5.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "1eae2aea7054b1aeaeb0d4f6f3bda7ec4f1c84ae24f1d08cd534fcbd0f96ec78"
        ]
      },
      "texture3": {
        "type": "texture",
        "file": "fb918796edc3d2221218db0811e240e72e340350008338b0c07a52bd353666a6.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "859b5de7244fac7ee17aafdd1b6a1940596cafcef8ce42470630218c6958fc20"
        ]
      }
    }
  },
  "appearance": "平静湖水倒映薄雾中的山脊和天空，远处层次逐渐褪色，地平线附近为暖黄光，前景反射随细小水纹扰动。",
  "mechanism": "生成相机、湖面与远山交点，沿视线穿过山体和体积云，按水面波动重取反射光线。结合三张输入纹理与距离雾，从天空到前景输出连续的景深、倒影和晨雾。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MsB3WR)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
