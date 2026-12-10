# Celtic Knots Zoo: Wood Carving

`compose/st-DlX3Ds` · 从空图实现完整场景 · test

## 需要实现的行为

在网格中挑选边界能接合的绳结单元并保持已选取的邻接状态，单独更新键鼠相机。按绳结路径与木材输入生成切削深浅、木纹与光照，累计稳定采样，最终执行局部滤波与色调映射。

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
    "numberOfReferenceBuffers": 3,
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "keyboard1": {
        "type": "keyboard"
      },
      "texture1": {
        "type": "texture",
        "file": "1f7dca9c22f324751f2a5a59c9b181dfe3b5564a04b724c657732d0bf09c99db.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "5faab9d2dfa095128bd2b5a21b201635090447ba92f6806a4eb23c90cc7c9c83"
        ]
      }
    }
  },
  "appearance": "斜看棕色木雕表面，交错绳结在浅木色凸边与深褐凹槽之间反复穿越，重复图案随透视向远端缩小。",
  "mechanism": "在网格中挑选边界能接合的绳结单元并保持已选取的邻接状态，单独更新键鼠相机。按绳结路径与木材输入生成切削深浅、木纹与光照，累计稳定采样，最终执行局部滤波与色调映射。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/DlX3Ds)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
