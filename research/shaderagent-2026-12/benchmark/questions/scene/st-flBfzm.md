# 四次曲面实根筛选驱动的镜面反射

`scene/st-flBfzm` · 补全固定渲染阶段 · test

## 需要实现的行为

使用既有键盘与控制状态，由相机射线求四次曲面的有效交点、法线及反射，采样环境立方体并作显示变换，输出最终曲面图像。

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
      "type": "cube",
      "files": [
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_1.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_2.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_3.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_4.jpg",
        "../media/488bd40303a2e2b9a71987e48c66ef41f5e937174bf316d3ed0e86410784b919_5.jpg"
      ],
      "vflip": false,
      "filter": "mipmap",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "pass": "A",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 3,
      "type": "keyboard",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "反射体与环境构成高饱和多重曲面条带，粉、青、紫与黄色反复映入中央曲面，反射边界应随几何曲率连续。",
  "mechanism": "使用既有键盘与控制状态，由相机射线求四次曲面的有效交点、法线及反射，采样环境立方体并作显示变换，输出最终曲面图像。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/flBfzm)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
