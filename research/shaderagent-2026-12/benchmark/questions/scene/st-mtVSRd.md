# HDR 阈值、鬼影、halo 与多尺度眩光

`scene/st-mtVSRd` · 补全固定渲染阶段 · test

## 需要实现的行为

读取预滤亮区、原始环境画面与镜头纹理，将鬼影、光晕与主图按相机方向合成。完成曝光、色彩处理与显示输出。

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
      "filter": "mipmap",
      "wrap": "clamp"
    },
    {
      "slot": 1,
      "pass": "B",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 2,
      "pass": "C",
      "frame": "current",
      "filter": "linear",
      "wrap": "clamp"
    },
    {
      "slot": 3,
      "type": "texture",
      "file": "../media/8979352a182bde7c3c651ba2b2f4e0615de819585cc37b7175bcefbca15a6683.jpg",
      "vflip": true,
      "filter": "mipmap",
      "wrap": "repeat"
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "室内斜向视角中，上方强白光源在镜头内形成亮斑、色晕和散射，暗部可辨轮廓与建筑纹理。",
  "mechanism": "读取预滤亮区、原始环境画面与镜头纹理，将鬼影、光晕与主图按相机方向合成。完成曝光、色彩处理与显示输出。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mtVSRd)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
