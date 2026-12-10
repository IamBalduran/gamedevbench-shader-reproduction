# Tesla Valve

`compose/st-sdVfzy` · 从空图实现完整场景 · test

## 需要实现的行为

按阀门的分叉轮廓建立粒子边界，更新位置、碰撞与邻近格候选。把实时粒子状态栅格化并滤波，然后叠加原纹理、梯度与照明显示阀体、流道和各处粒子浓度。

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
        "file": "cb49c003b454385aa9975733aff4571c62182ccdda480aaba9a8d250014f00ec.png",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "54ad95664c4e751aa31d449291f1e7af0731fed996b76b663e2fe0a53e118e65"
        ]
      },
      "texture2": {
        "type": "texture",
        "file": "8de3a3924cb95bd0e95a443fff0326c869f9d4979cd1d5b6e94e2a01f5be53e9.jpg",
        "size": [
          512,
          512
        ],
        "sha256": [
          "40b3ec5c9dd4ccb1558c5dc27eb5ce9b3fd458dc01dff52eda5071e7d0cd528a"
        ]
      }
    }
  },
  "appearance": "横向视图展示串联的 Tesla 阀通道，右侧有红色粒子或流体储区。流动在分岔处改变方向，通道外的边界保持清晰。",
  "mechanism": "按阀门的分叉轮廓建立粒子边界，更新位置、碰撞与邻近格候选。把实时粒子状态栅格化并滤波，然后叠加原纹理、梯度与照明显示阀体、流道和各处粒子浓度。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdVfzy)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
