# Q321 Texture Sketchbook

`compose/st-WdGGWh` · 从空图实现完整场景 · calibration

## 需要实现的行为

建立由键盘驱动的选项、相机和历史状态。按当前选择构造程序化材质纹样、分形噪声、边缘轮廓与凹凸，响应着色器启用的切换/拖动操作，输出相应材料的平铺或表面展示。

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
  "appearance": "整个画幅是一块红褐色、多尺度斑驳的粗糙表面。细粒、浅色包体和深色孔洞叠加，避免出现均匀白噪点。",
  "mechanism": "建立由键盘驱动的选项、相机和历史状态。按当前选择构造程序化材质纹样、分形噪声、边缘轮廓与凹凸，响应着色器启用的切换/拖动操作，输出相应材料的平铺或表面展示。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/WdGGWh)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
