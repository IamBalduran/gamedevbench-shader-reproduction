# Lens Flare Post-Processing

`compose/st-mtVSRd` · 从空图实现完整场景 · test

## 需要实现的行为

随原相机从环境立方体获得 HDR 场景与明亮光源，提取、滤波并扭曲不同尺度的亮区。把耀斑鬼影、晕环与提供的镜头纹理按屏幕位置合回原图，保留亮源与暗部的相对曝光。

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
      "texture1": {
        "type": "texture",
        "file": "8979352a182bde7c3c651ba2b2f4e0615de819585cc37b7175bcefbca15a6683.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "2796cc3416a444fc5c29853686a1594ba6cacb2225c00c981a5b3c1a5cab8932"
        ]
      }
    }
  },
  "appearance": "室内斜向视角中，上方强白光源在镜头内形成亮斑、色晕和散射，暗部可辨轮廓与建筑纹理。",
  "mechanism": "随原相机从环境立方体获得 HDR 场景与明亮光源，提取、滤波并扭曲不同尺度的亮区。把耀斑鬼影、晕环与提供的镜头纹理按屏幕位置合回原图，保留亮源与暗部的相对曝光。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mtVSRd)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
