# Sutured Satin

`compose/st-sdByzV` · 从空图实现完整场景 · test

## 需要实现的行为

推进相互依赖的织物形变、约束和表面状态，为缝合部分生成连续位置、方向与法线。将模拟结果交给最终材质，按各向异性高光、色散和环境立方体采样表现丝线与褶皱。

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
      "cube1": {
        "type": "cube",
        "files": [
          "94284d43be78f00eb6b298e6d78656a1b34e2b91b34940d02f1ca8b22310e8a0.png",
          "94284d43be78f00eb6b298e6d78656a1b34e2b91b34940d02f1ca8b22310e8a0_1.png",
          "94284d43be78f00eb6b298e6d78656a1b34e2b91b34940d02f1ca8b22310e8a0_2.png",
          "94284d43be78f00eb6b298e6d78656a1b34e2b91b34940d02f1ca8b22310e8a0_3.png",
          "94284d43be78f00eb6b298e6d78656a1b34e2b91b34940d02f1ca8b22310e8a0_4.png",
          "94284d43be78f00eb6b298e6d78656a1b34e2b91b34940d02f1ca8b22310e8a0_5.png"
        ],
        "size": [
          256,
          256
        ],
        "sha256": [
          "117ea4d5652bb7867ef3f5a6311ea78c1760b13d180df65e7ed2b7e646d02da9",
          "181fd58b637881b5a5eba88d6eb569f058953c7b689ecf74f86e75d9f1b10831",
          "b8e21704bd1568789a62e71ff30a003d3795623a6a815d2c2c3d92f22be003cb",
          "ba45d8661d4a5fc6101edbc0a20c0ddfbd4340412b7db7f4b0e309eeaa0e377d",
          "f8e609f4b6d943c519d4d3ab8b4733c70ea4f262d1e1bb959127c061a2f68fe3",
          "4fc0efb7e74c0e67cb2b4d65b9968ee689f1107dadc7fbf8964538569694a8ba"
        ]
      }
    }
  },
  "appearance": "中央区域的深色丝缎向外张开，细密织纹与蓝金色方向性高光形成放射状起伏，褶皱边缘有局部缝合感。",
  "mechanism": "推进相互依赖的织物形变、约束和表面状态，为缝合部分生成连续位置、方向与法线。将模拟结果交给最终材质，按各向异性高光、色散和环境立方体采样表现丝线与褶皱。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/sdByzV)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
