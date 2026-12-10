# Himalayas

`compose/st-MdGfzh` · 从空图实现完整场景 · test

## 需要实现的行为

生成并缓存地形、云层所需的程序化噪声。用原式相机光线追踪山体高度与积雪法线，按天气密度积分体积云、遮光和前向散射；以历史重投影稳定结果，最后叠加天光及镜头效果。窗口和鼠标改变时更新对应缓存。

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
    "inputMedia": {}
  },
  "appearance": "近处暗石和白雪棱脊遮住远方多层山峰，左侧留出较暗的前景，天空有淡蓝和白云，远峰的反差比近峰低。",
  "mechanism": "生成并缓存地形、云层所需的程序化噪声。用原式相机光线追踪山体高度与积雪法线，按天气密度积分体积云、遮光和前向散射；以历史重投影稳定结果，最后叠加天光及镜头效果。窗口和鼠标改变时更新对应缓存。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MdGfzh)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
