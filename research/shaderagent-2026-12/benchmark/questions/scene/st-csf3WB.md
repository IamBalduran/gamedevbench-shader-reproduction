# 曲率符号驱动的磨损与沉积遮罩

`scene/st-csf3WB` · 补全固定渲染阶段 · calibration

## 需要实现的行为

从既有图块与三张外部纹理组成金属距离场，对透视射线求交和法线，计算纹理凹凸、软阴影、遮蔽和环境反射。保存供后续景深使用的主渲染输出。

## 宿主与输入

冻结其余着色阶段，按完整反馈历史运行并比较最终帧。

## 提交接口

```text
void mainImage(out vec4 color, in vec2 pixel)
```

## 评分

在四组画幅、时钟和交互条件下重放历史，比较最终帧和适用的阶段输出。各检查点评分见校准文件。

## 输入约束与工程细节

```json
{
  "channels": [
    {
      "slot": 0,
      "pass": "A",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/f735bee5b64ef98879dc618b016ecf7939a5756040c2cde21ccb15e69a6e1cfb.png",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "type": "texture",
      "file": "../media/bd6464771e47eed832c5eb2cd85cdc0bfc697786b903bfd30f890f9d4fc36657.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 3,
      "type": "texture",
      "file": "../media/08b42b43ae9d3c0605da11d0eac86618ea888e62cdd9518ee8b9097488b31560.png",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "紫灰色金属的折面与竖向凹槽占满近景，上沿反射一道亮光。折痕处的暗部、微纹理与粗糙反射不能混成单一颜色。",
  "mechanism": "从既有图块与三张外部纹理组成金属距离场，对透视射线求交和法线，计算纹理凹凸、软阴影、遮蔽和环境反射。保存供后续景深使用的主渲染输出。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csf3WB)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
