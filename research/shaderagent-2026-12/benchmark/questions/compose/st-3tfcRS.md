# Liquid in glass

`compose/st-3tfcRS` · 从空图实现完整场景 · development

## 需要实现的行为

更新相机姿态与交互历史，构造容器、液面、玻璃壁和内部界面。对各界面求交并分配折射、Fresnel 反射和全内反射，沿分支采样提供的环境立方体。把得到的透明液体画面传给最终显示阶段。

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
    "usesCommonInReference": false,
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
      "keyboard1": {
        "type": "keyboard"
      }
    }
  },
  "appearance": "玻璃与淡紫色液体占据主体，背景暖棕色室内环境在容器后失去焦点；表面高光、液面和层间折射应产生相对位移。",
  "mechanism": "更新相机姿态与交互历史，构造容器、液面、玻璃壁和内部界面。对各界面求交并分配折射、Fresnel 反射和全内反射，沿分支采样提供的环境立方体。把得到的透明液体画面传给最终显示阶段。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3tfcRS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
