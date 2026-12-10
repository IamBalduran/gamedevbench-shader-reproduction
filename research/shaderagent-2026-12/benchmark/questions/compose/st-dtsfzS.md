# Bent Normals for SDF

`compose/st-dtsfzS` · 从空图实现完整场景 · test

## 需要实现的行为

追踪建筑距离场得到表面，沿半球方向测量遮挡，估算弯曲法线与环境遮蔽。用弯曲方向而非简单法线查询给定天空与辐照度立方体，合成檐下、柱间和明面。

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
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "cube1": {
        "type": "cube",
        "files": [
          "488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919.jpg",
          "488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_1.jpg",
          "488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_2.jpg",
          "488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_3.jpg",
          "488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_4.jpg",
          "488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_5.jpg"
        ],
        "size": [
          256,
          256
        ],
        "sha256": [
          "e9076f35b0e33f5d6215f9a878c11a646be3a3e401fe5437e183b66bca4ba39b",
          "ab37d04a7f97227d96fdbab73bb2877e0296ec288b73e9a02646af34f91a713b",
          "dc572cd71cbfbdbcde703215f1af737452e81220eeefffd6e8bc6e6dc1b85013",
          "7e062ead89179b3635bbf70b40ccf9ef45e62c5b7ca109dafccd1812952929ce",
          "68eb5aa93b9d2b63a5975da761931e48cbc11276f8236c31784ae6e7d4b72dcb",
          "e4d42f270bf56bfe4ab00b319c809b786fcaca7d53d24b8099509db1b4e65e2b"
        ]
      },
      "cube2": {
        "type": "cube",
        "files": [
          "550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663.png",
          "550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_1.png",
          "550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_2.png",
          "550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_3.png",
          "550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_4.png",
          "550a8cce1bf403869fde66dddf6028dd171f1852f4a704a465e1b80d23955663_5.png"
        ],
        "size": [
          64,
          64
        ],
        "sha256": [
          "5fb0149e905143e41796d99c3c404e72cb2f1b5723c521902541fd085efa939a",
          "1fa062f6a34ade26dcc3209cf2306b1eb54f0ec69d24a9724e3d9cdcd0d1f454",
          "2b6fd90594c48860b213db1793c8cba3760c657f80319ab44c38870460a83e8c",
          "a1e2905e28acb458439a41f702278d015773088eba547d65b1f9e2f53c723009",
          "ca797d9a906fca2990ddcc4c58f7d0ddf67e2a0ccc93a37912742b968e0bf82c",
          "21c872bd45210dcf0252ffa56cbc01d8fb2ebe575cbbc3fe8f8e418af3277d2c"
        ]
      }
    }
  },
  "appearance": "带绿色石柱的建筑模型放在浅色地面，暗缝位于柱间与檐下。朝向开放天空的表面与深凹处应有不同的间接光。",
  "mechanism": "追踪建筑距离场得到表面，沿半球方向测量遮挡，估算弯曲法线与环境遮蔽。用弯曲方向而非简单法线查询给定天空与辐照度立方体，合成檐下、柱间和明面。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/dtsfzS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
