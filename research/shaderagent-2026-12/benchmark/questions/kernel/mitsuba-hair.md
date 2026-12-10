# 单根毛发的近场散射与色素吸收

`kernel/mitsuba-hair` · 数值函数 · development

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。求圆柱毛纤维在给定入射/出射角度的 R、TT、TRT 贡献。h=1.8x−.9，θi=2y−1，θo=2z−1，φ=π(2w−1)，η=1.1+.65·col1.x，α=.13·col1.w。γo=asin(h)，η′=sqrt(η²−sin²θi)/cosθi，γt=asin(h/η′)，cf=cosθi cosγo，ct=sqrt(1−(1−cf²)/η²)。F=.5[((cf−ηct)/(cf+ηct))²+((ηcf−ct)/(ηcf+ct))²]。T=exp(−(.05+2·吸收输入)·2cosγt/sqrt(1−(sinθi/η)²))，三瓣能量 A=(F,(1−F)²T,(1−F)²FT²)。每瓣 p=0,1,2 将 θo 分别加 (−2α,+α,+4α)，记为 t。v₀=.38+.62βm²，各瓣 v=(v₀,v₀/4,4v₀)。纵向 M=I₀(cosθi cos t/v)exp(−sinθi sin t/v)/(2v sinh(1/v))，I₀ 为零阶修正贝塞尔。方位中心 Φp=2pγt−2γo+pπ，角差 X=wrap(φ−Φp,−π,π)。s=.13+.75βn²，e=exp(−|X|/s)，截断 logistic N=e/[s(1+e)²tanh(π/(2s))]。RGB 三个槽依次给出 AₚMₚNₚ，A 通道是三个 Aₚ 之和。

## 宿主与输入

列 0：x 截面偏心 h 的编码，y 入射纵角，z 出射纵角，w 方位角差；列 1：x 折射率，y 纵向粗糙度 βm，z 方位粗糙度 βn，w 鳞片倾角编码；列 2：x 单波长吸收系数编码。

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
  "inputs": "列 0：x 截面偏心 h 的编码，y 入射纵角，z 出射纵角，w 方位角差；列 1：x 折射率，y 纵向粗糙度 βm，z 方位粗糙度 βn，w 鳞片倾角编码；列 2：x 单波长吸收系数编码。"
}
```

## 原始工程

[GitHub](https://github.com/mitsuba-renderer/mitsuba3/blob/aa01500f57770a4ef0b067693cae08b3e8a2ac73/src/bsdfs/hair.cpp)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
