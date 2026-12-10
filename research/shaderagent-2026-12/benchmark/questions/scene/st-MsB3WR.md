# 静水湖面二次追踪远山与云雾

`scene/st-MsB3WR` · 补全固定渲染阶段 · test

## 需要实现的行为

生成相机、湖面与远山交点，沿视线穿过山体和体积云，按水面波动重取反射光线。结合三张输入纹理与距离雾，从天空到前景输出连续的景深、倒影和晨雾。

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
      "type": "texture",
      "file": "../media/f735bee5b64ef98879dc618b016ecf7939a5756040c2cde21ccb15e69a6e1cfb.png",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/52d2a8f514c4fd2d9866587f4d7b2a5bfa1a11a0e772077d7682deb8b3b517e5.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    },
    {
      "slot": 2,
      "type": "texture",
      "file": "../media/fb918796edc3d2221218db0811e240e72e340350008338b0c07a52bd353666a6.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "平静湖水倒映薄雾中的山脊和天空，远处层次逐渐褪色，地平线附近为暖黄光，前景反射随细小水纹扰动。",
  "mechanism": "生成相机、湖面与远山交点，沿视线穿过山体和体积云，按水面波动重取反射光线。结合三张输入纹理与距离雾，从天空到前景输出连续的景深、倒影和晨雾。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MsB3WR)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
