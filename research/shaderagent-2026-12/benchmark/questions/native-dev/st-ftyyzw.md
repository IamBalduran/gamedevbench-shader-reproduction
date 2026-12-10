# 极光帘的分层体积积分

`native-dev/st-ftyyzw` · 原生函数开发题 · development

## 需要实现的行为

沿照相机射线在大气层内积分缓慢变化的发光带，亮带要细长且断续，靠近地平线淡出；以绿色为主，随采样高度改变颜色和透明度。天空与水中倒影都从这个函数取样。

## 宿主与输入

ro 为世界坐标起点（约 vec3(0,0,-6.7)），rd 为归一化视线；天空与反射调用前均令 rd.y≥0。float triNoise2d(in vec2 p,float spd) 返回约 0..0.55 的动态带状噪声，float hash21(in vec2 n) 为像素抖动，time 和 gl_FragCoord 可用。输出 RGB 为已经乘透明度的发光贡献，alpha 为不透明度；调用方再做 smoothstep。相机、星空、海面、反射和散焦已实现。

## 提交接口

```text
vec4 aurora(vec3 ro, vec3 rd)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "沿照相机射线在大气层内积分缓慢变化的发光带，亮带要细长且断续，靠近地平线淡出；以绿色为主，随采样高度改变颜色和透明度。天空与水中倒影都从这个函数取样。",
  "context": "ro 为世界坐标起点（约 vec3(0,0,-6.7)），rd 为归一化视线；天空与反射调用前均令 rd.y≥0。float triNoise2d(in vec2 p,float spd) 返回约 0..0.55 的动态带状噪声，float hash21(in vec2 n) 为像素抖动，time 和 gl_FragCoord 可用。输出 RGB 为已经乘透明度的发光贡献，alpha 为不透明度；调用方再做 smoothstep。相机、星空、海面、反射和散焦已实现。",
  "callSites": [
    "vec4 aur = smoothstep(0.,1.5,aurora(ro,rd))*fade;",
    "vec4 aur = smoothstep(0.0,2.5,aurora(ro,rd));"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ftyyzw)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
