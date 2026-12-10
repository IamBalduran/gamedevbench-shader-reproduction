# waynoka oklahoma tornado, 1898

`compose/st-sdGGDR` · 从空图实现完整场景 · development

## 需要实现的行为

沿相机光线积分风暴云、漏斗、贴地云和地表层次，将噪声随时间推进并用历史稳定结果。建立多尺度亮度滤波和辉光层，最后合成具有旧照片质感的黑白风暴画面。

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
      }
    }
  },
  "appearance": "黑白风暴云横跨天空，画面中央下方的细长漏斗落向暗色地平线。云带要有体积和不均匀的密度。",
  "mechanism": "沿相机光线积分风暴云、漏斗、贴地云和地表层次，将噪声随时间推进并用历史稳定结果。建立多尺度亮度滤波和辉光层，最后合成具有旧照片质感的黑白风暴画面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdGGDR)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
