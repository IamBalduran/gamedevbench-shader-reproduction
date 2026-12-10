# Binary Search for SDFs

`compose/st-wlGcWG` · 从空图实现完整场景 · development

## 需要实现的行为

构造相同的有符号距离场，分别用常规步进与带二分细化的求交方式渲染两幅视图。对命中点计算法线、环境遮蔽及调色；叠加原有对比标记，让轮廓差异和迭代表现可以直接观察。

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
  "appearance": "高彩色灯笼街景并排呈现两块相邻视图，暖红灯笼与青色房檐保持清楚。比较几何边界的命中与迭代造成的细节差异。",
  "mechanism": "构造相同的有符号距离场，分别用常规步进与带二分细化的求交方式渲染两幅视图。对命中点计算法线、环境遮蔽及调色；叠加原有对比标记，让轮廓差异和迭代表现可以直接观察。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/wlGcWG)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
