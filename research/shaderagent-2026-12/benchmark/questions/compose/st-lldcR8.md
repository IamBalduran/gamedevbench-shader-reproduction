# Portal - iOS AR

`compose/st-lldcR8` · 从空图实现完整场景 · test

## 需要实现的行为

重建桌面机位、室内立柱与门框的几何，沿每条光线裁剪门内外，使用提供的两张纹理构成桌面背景及材质。按多边形面积光、软阴影和遮蔽着色并输出整幅长廊。桌面路径按其自身相机逻辑运行；手机相机、姿态和 mainVR 属于另行标明的范围。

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
    "usesCommonInReference": true,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {
      "texture1": {
        "type": "texture",
        "file": "79520a3d3a0f4d3caa440802ef4362e99d54e12b1392973e4ea321840970a88a.jpg",
        "size": [
          1024,
          1024
        ],
        "sha256": [
          "f25103e7028fa98cbc3054e53576ff17f277fd2409b9e45912316641dbfd5d1f"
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
  "appearance": "桌面相机看向一间深青灰色的几何长廊。前后有多根矩形立柱，中间细长的亮门洞透出另一侧白天的纹理；门洞只在开口区域可见。",
  "mechanism": "重建桌面机位、室内立柱与门框的几何，沿每条光线裁剪门内外，使用提供的两张纹理构成桌面背景及材质。按多边形面积光、软阴影和遮蔽着色并输出整幅长廊。桌面路径按其自身相机逻辑运行；手机相机、姿态和 mainVR 属于另行标明的范围。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/lldcR8)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
