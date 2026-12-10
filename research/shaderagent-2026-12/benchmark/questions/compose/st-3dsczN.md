# Bokeh particles - 8x voronoi

`compose/st-3dsczN` · 从空图实现完整场景 · test

## 需要实现的行为

跨帧更新粒子位置、速度和视场内的候选粒子索引；按八层 Voronoi 邻近候选计算每个像素能看见的散焦圆盘与光圈覆盖。最后合成高亮、泛光及色调映射，维持移动粒子的前后遮挡。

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
    "inputMedia": {}
  },
  "appearance": "大大小小的圆形光斑交叠占满画面，青绿、乳白和少量淡粉光点分布在前后不同焦距；部分点有清楚圆边，另一些已散成柔光。",
  "mechanism": "跨帧更新粒子位置、速度和视场内的候选粒子索引；按八层 Voronoi 邻近候选计算每个像素能看见的散焦圆盘与光圈覆盖。最后合成高亮、泛光及色调映射，维持移动粒子的前后遮挡。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3dsczN)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
