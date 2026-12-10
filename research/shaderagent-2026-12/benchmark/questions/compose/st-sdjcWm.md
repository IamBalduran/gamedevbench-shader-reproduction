# Rotating black hole

`compose/st-sdjcWm` · 从空图实现完整场景 · development

## 需要实现的行为

生成朝向黑洞的相机射线，随位置更新光线方向并与旋转吸积盘相交。按盘内密度、速度与发射颜色累积辐射，逃逸光线采样给定背景，输出被引力透镜扭曲的黑洞轮廓和盘面。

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
  "appearance": "中央黑洞遮挡一部分明亮的金橙色吸积盘，盘面从黑洞上方绕过并在下方形成另一条亮弧，远处为暗星空。",
  "mechanism": "生成朝向黑洞的相机射线，随位置更新光线方向并与旋转吸积盘相交。按盘内密度、速度与发射颜色累积辐射，逃逸光线采样给定背景，输出被引力透镜扭曲的黑洞轮廓和盘面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdjcWm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
