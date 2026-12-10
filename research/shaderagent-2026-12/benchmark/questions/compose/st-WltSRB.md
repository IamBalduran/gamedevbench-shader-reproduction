# ACEScg

`compose/st-WltSRB` · 从空图实现完整场景 · test

## 需要实现的行为

构造球体、地板、光源及设置状态，对相机路径采样，并在工作色空间中累计辐射。依据显示模式执行 ACEScg/线性空间转换、色调曲线和输出传递函数，保留高饱和色块及阴影交界。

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
      }
    }
  },
  "appearance": "黑色背景中一枚绿球位于红蓝相邻平面上。比较球面亮部、蓝紫阴影交界以及高饱和颜色过渡。",
  "mechanism": "构造球体、地板、光源及设置状态，对相机路径采样，并在工作色空间中累计辐射。依据显示模式执行 ACEScg/线性空间转换、色调曲线和输出传递函数，保留高饱和色块及阴影交界。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/WltSRB)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
