# 距离遮罩与梯度着色生成机械纹理

`scene/st-WdGGWh` · 补全固定渲染阶段 · calibration

## 需要实现的行为

根据现成的键盘/视图状态选择程序化材料，组合噪声、重复纹样、边缘及高光，按选择的预览/透明通道输出纹理展示。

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
    }
  ],
  "inputs": "Shadertoy WebGL 2 uniform ABI",
  "appearance": "整个画幅是一块红褐色、多尺度斑驳的粗糙表面。细粒、浅色包体和深色孔洞叠加，避免出现均匀白噪点。",
  "mechanism": "根据现成的键盘/视图状态选择程序化材料，组合噪声、重复纹样、边缘及高光，按选择的预览/透明通道输出纹理展示。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/WdGGWh)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
