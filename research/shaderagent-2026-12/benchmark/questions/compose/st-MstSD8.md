# Matrix Lobby Scene (MP)

`compose/st-MstSD8` · 从空图实现完整场景 · test

## 需要实现的行为

依次追踪大厅柱列、墙地面和受损几何以获得深度及材质命中，按场景时间加入碎屑、墙面破损和动态事件。使用作者提供的贴图计算石材法线、遮挡、照明、反射及最终镜头颜色。评分覆盖大厅桌面视觉序列。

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
        "file": "fb918796edc3d2221218db0811e240e72e340350008338b0c07a52bd353666a6.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "859b5de7244fac7ee17aafdd1b6a1940596cafcef8ce42470630218c6958fc20"
        ]
      },
      "texture3": {
        "type": "texture",
        "file": "92d7758c402f0927011ca8d0a7e40251439fba3a1dac26f5b8b62026323501aa.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "bf1c3488a84e8d13381bca53dff4cdeefff42d90cc375d0ff3d44bebc76864b1"
        ]
      }
    }
  },
  "appearance": "相机沿绿色老式大厅的中轴线观察，柱廊与地板向消失点收束。亮顶灯、石材反射和随时间变化的碎屑共同构成画面。",
  "mechanism": "依次追踪大厅柱列、墙地面和受损几何以获得深度及材质命中，按场景时间加入碎屑、墙面破损和动态事件。使用作者提供的贴图计算石材法线、遮挡、照明、反射及最终镜头颜色。评分覆盖大厅桌面视觉序列。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MstSD8)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
