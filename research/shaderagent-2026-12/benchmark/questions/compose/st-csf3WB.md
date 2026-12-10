# Metal'occ

`compose/st-csf3WB` · 从空图实现完整场景 · calibration

## 需要实现的行为

先生成可重复的几何图块场，再用纹理和该图块场定义金属面的距离场。追踪几何，计算凹凸、遮蔽、软阴影与反射。最后按屏幕位置和弥散圆做景深，输出金属凹槽的最终画面。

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
    "numberOfReferenceBuffers": 2,
    "usesCommonInReference": true,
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
        "file": "bd6464771e47eed832c5eb2cd85cdc0bfc697786b903bfd30f890f9d4fc36657.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "dfb04d6ffc4256cd152110421f44a2b8106c1a56e054a735e838708c9a2cfd45"
        ]
      },
      "texture3": {
        "type": "texture",
        "file": "08b42b43ae9d3c0605da11d0eac86618ea888e62cdd9518ee8b9097488b31560.png",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "8595ce0bb0e1250633a0e6ca78620e49a618fc7c703d1cc5f291b668cc570b93"
        ]
      }
    }
  },
  "appearance": "紫灰色金属的折面与竖向凹槽占满近景，上沿反射一道亮光。折痕处的暗部、微纹理与粗糙反射不能混成单一颜色。",
  "mechanism": "先生成可重复的几何图块场，再用纹理和该图块场定义金属面的距离场。追踪几何，计算凹凸、遮蔽、软阴影与反射。最后按屏幕位置和弥散圆做景深，输出金属凹槽的最终画面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csf3WB)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
