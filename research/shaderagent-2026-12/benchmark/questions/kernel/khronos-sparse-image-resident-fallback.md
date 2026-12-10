# 依据稀疏采样的驻留状态逐级回退

`kernel/khronos-sparse-image-resident-fallback` · 数值函数 · test

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。虚拟纹理长宽 256。令 u=fract(UV)，两条导数 D=(2·编码−1)·2^(−9+3z)。请求级 k=clamp(floor(log₂(max(1,256 max(|Dx|,|Dy|)))+w−.5+1e−5),0,2)。微小正偏移用于统一浮点整数边界。从 k 起逐级尝试，级 j 每轴 n=4>>j 页，以 floor(nu) 读取该级的二维页表。条目 b=min(63,floor(64v))，b<32 表示缺页；否则物理页序号 p=b−32，8×4 图集的坐标为(p mod 8,floor(p/8))。找到祖先时必须以该祖先的页网格重算 f=fract(nu)，每物理页32像素、边界一像素。RG=(物理页坐标+(1+30f)/32)/(8,4)，BA=(j/2,k/2)。全部缺页输出(−1,−1,−1,k/2)。

## 宿主与输入

列 0：xy 可平铺 UV，z 导数幅度因子，w LOD 偏置编码；列 1：xy 与 zw 分别为 dUV/dx、dUV/dy 的向量编码；列 2：LOD 0 的 4×4 页表，第 0 行的四页；列 3：LOD 0 的 4×4 页表，第 1 行的四页；列 4：LOD 0 的 4×4 页表，第 2 行的四页；列 5：LOD 0 的 4×4 页表，第 3 行的四页；列 6：LOD 1 的 2×2 页表，行优先；列 7：x 为 LOD 2 根页。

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
  "inputs": "列 0：xy 可平铺 UV，z 导数幅度因子，w LOD 偏置编码；列 1：xy 与 zw 分别为 dUV/dx、dUV/dy 的向量编码；列 2：LOD 0 的 4×4 页表，第 0 行的四页；列 3：LOD 0 的 4×4 页表，第 1 行的四页；列 4：LOD 0 的 4×4 页表，第 2 行的四页；列 5：LOD 0 的 4×4 页表，第 3 行的四页；列 6：LOD 1 的 2×2 页表，行优先；列 7：x 为 LOD 2 根页。"
}
```

## 原始工程

[GitHub](https://github.com/KhronosGroup/Vulkan-Samples/blob/0a97dba1e71b8fa191afb012b784ebad477ccf5a/shaders/sparse_image/glsl/sparse.frag)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
