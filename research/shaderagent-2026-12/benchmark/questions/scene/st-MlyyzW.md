# 表盘盖玻璃划痕与下层金属的独立粗糙度

`scene/st-MlyyzW` · 补全固定渲染阶段 · test

## 需要实现的行为

以公开指定的环境立方体与已有几何/材质为输入，对抖动相机射线做镜面及路径采样，RGB 累加辐射，A 累加样本数；重置时写入新样本。

## 宿主与输入

只评分指定替代环境图照明下的 Buffer B 辐射累积。原作环境图文件名缺失，本题不能衡量历史最终画面的一致性。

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
        "../media/793a105653fbdadabdc1325ca08675e1ce48ae5f12e37973829c87bea4be3232.png",
        "../media/793a105653fbdadabdc1325ca08675e1ce48ae5f12e37973829c87bea4be3232_1.png",
        "../media/793a105653fbdadabdc1325ca08675e1ce48ae5f12e37973829c87bea4be3232_2.png",
        "../media/793a105653fbdadabdc1325ca08675e1ce48ae5f12e37973829c87bea4be3232_3.png",
        "../media/793a105653fbdadabdc1325ca08675e1ce48ae5f12e37973829c87bea4be3232_4.png",
        "../media/793a105653fbdadabdc1325ca08675e1ce48ae5f12e37973829c87bea4be3232_5.png"
      ],
      "vflip": true,
      "filter": "mipmap",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "type": "texture",
      "file": "../media/1f7dca9c22f324751f2a5a59c9b181dfe3b5564a04b724c657732d0bf09c99db.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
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
      "pass": "B",
      "frame": "previous",
      "filter": "linear",
      "wrap": "clamp"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "怀表近摄要求在同一位置读出两层细节。表盖划痕亮起时，下方刻度与金属高光仍有各自的频率和清晰度。",
  "mechanism": "以公开指定的环境立方体与已有几何/材质为输入，对抖动相机射线做镜面及路径采样，RGB 累加辐射，A 累加样本数；重置时写入新样本。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/MlyyzW)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
