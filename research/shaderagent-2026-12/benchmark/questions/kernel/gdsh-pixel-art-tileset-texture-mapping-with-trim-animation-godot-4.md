# 像素图集的分面寻址、边缘饰带与逐帧动画

`kernel/gdsh-pixel-art-tileset-texture-mapping-with-trim-animation-godot-4` · 数值函数 · test

## 需要实现的行为

像素装饰条动画的朝向和图集寻址。各输入分量均落在 [0,1]，向量按题内说明解码。主绝对法线 X≥Z 时按 X 正负选右/左，否则按 Z 正负选前/后。起始瓦片 floor(12·对应分量)。动画帧 floor(8X·(1+3Y)) mod 4。16 格 4×4 图集，返回瓦片内部 UV、面索引/3 及帧/3。

## 宿主与输入

第 0 列 XY 为局部纹理坐标，ZW 编码世界 X/Z 法线分量
第 1 列 四个分量为右、左、前、后面的动画起始瓦片比例
第 2 列 X 为归一化时间，Y 为帧率比例

## 提交接口

```text
vec4 solve(int row)
```

## 评分

正常、边界、输入干预和保留样本分别占 20%、20%、30%、30%。同一行四个浮点分量都在题面容差内才计对。

## 输入约束与工程细节

```json
{
  "atol": 0.0002,
  "rtol": 0.002,
  "inputs": "第 0 列 XY 为局部纹理坐标，ZW 编码世界 X/Z 法线分量\n第 1 列 四个分量为右、左、前、后面的动画起始瓦片比例\n第 2 列 X 为归一化时间，Y 为帧率比例"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/pixel-art-tileset-texture-mapping-with-trim-animation-godot-4/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
