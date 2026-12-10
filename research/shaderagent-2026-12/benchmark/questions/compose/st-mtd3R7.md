# screen space ambient occlusion

`compose/st-mtd3R7` · 从空图实现完整场景 · development

## 需要实现的行为

由相机射线获得盒体与地面的可见位置、法线及深度。根据屏幕邻域的深度/法线采样估计遮蔽，处理背景和几何边缘，再合成明亮表面及局部接触暗部。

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
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "白色平面上叠置浅灰箱体，暗背景衬托几何边缘。接地处、盒体交线和窄缝应出现局部灰色环境遮蔽。",
  "mechanism": "由相机射线获得盒体与地面的可见位置、法线及深度。根据屏幕邻域的深度/法线采样估计遮蔽，处理背景和几何边缘，再合成明亮表面及局部接触暗部。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mtd3R7)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
