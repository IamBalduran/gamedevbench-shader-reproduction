# 角色眼睛的程序虹膜、视线与高光遮罩

`kernel/gdsh-anime-style-eyes-procedural-anime-eye-shader` · 数值函数 · calibration

## 需要实现的行为

从 anime_eyes_v7 的眼球方向和 UV 计算虹膜边缘距离、瞳孔和两个光斑。局部视线 normalize(vec3(2·C0.zw−1,1))，眼心是 0.5+0.2·视线.xy·(1,−1)。虹膜相对坐标 q=(UV−眼心)·(1.2,1)，光斑相对坐标 s=(UV−眼心)·1.2。半径 R=0.15+0.15C1.x，抖动 j=1+0.05sin(25·C1.y·6)。输出 R 通道为带符号的归一化椭圆距离 |q|/R−1。GBA 依次输出 |q|<0.5R，|s+(0.35,0.35)R|<0.30Rj，|s−(0.35,0.35)R|<0.15Rj 的布尔值。

## 宿主与输入

C0.xy 眼睛 UV，zw 编码局部目标偏移
C1.x 半径编码，y 六秒内的时间比率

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
  "inputs": "C0.xy 眼睛 UV，zw 编码局部目标偏移\nC1.x 半径编码，y 六秒内的时间比率"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/anime-style-eyes-procedural-anime-eye-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
