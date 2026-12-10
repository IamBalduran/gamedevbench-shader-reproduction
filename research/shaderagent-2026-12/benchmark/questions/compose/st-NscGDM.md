# Caustics 4

`compose/st-NscGDM` · 从空图实现完整场景 · calibration

## 需要实现的行为

以提供的纹理及随机状态建立动态水面样本，更新光线/粒子位置和近邻表。将折射光聚集成能量线段，跨帧保存和积累，再输出蓝色水底与动态焦散。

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
    "inputMedia": {
      "keyboard1": {
        "type": "keyboard"
      },
      "texture1": {
        "type": "texture",
        "file": "ad56fba948dfba9ae698198c109e71f118a54d209c0ea50d77ea546abad89c57.png",
        "size": [
          512,
          512
        ],
        "sha256": [
          "4d0c9886f97a362824c1e21d26ff40a16469564c4ad7e0ce73aab5b392541b04"
        ]
      }
    }
  },
  "appearance": "画幅由蓝色水底焦散铺满，亮线随水面变化聚焦和分裂，局部形成尖锐交点，暗色底面仍可见。",
  "mechanism": "以提供的纹理及随机状态建立动态水面样本，更新光线/粒子位置和近邻表。将折射光聚集成能量线段，跨帧保存和积累，再输出蓝色水底与动态焦散。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/NscGDM)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
