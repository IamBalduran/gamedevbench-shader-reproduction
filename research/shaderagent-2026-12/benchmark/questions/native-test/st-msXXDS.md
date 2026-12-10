# 四波长大气的分段入射散射

`native-test/st-msXXDS` · 原生函数迁移题 · test

## 需要实现的行为

沿给定视线做等距中点采样，输出到相机的四波长路径辐亮度并写出终点透射率。分开计算分子与气溶胶的直接入射项，加上已有多重散射近似；每段对恒定消光做解析积分，按到达该段的透射率累加。

## 宿主与输入

ray_dir 已归一化，地心在原点。dt=t_d/float(IN_SCATTERING_STEPS)，高度=length(x)−EARTH_RADIUS，归一化高度再除 ATMOSPHERE_THICKNESS。太阳方向 get_sun_direction(iTime)，散射角余弦用 dot(-ray_dir,sunDir)，查表的天顶余弦用 dot(normalize(x),sunDir)。已有 molecular_phase_function(cosTheta)、aerosol_phase_function(cosTheta)、get_atmosphere_collision_coefficients(h,out aerosolAbs,out aerosolScat,out molecularAbs,out molecularScat,out extinction)，以上光谱量均为 vec4。transmittance_from_lut(iChannel0,zenithCos,hNorm) 给到太阳的透射率，get_multiple_scattering(iChannel0,zenithCos,hNorm,length(x)) 给散射近似。每类散射系数乘以对应相函数和太阳透射率的积再加多散射的组合，两类光源项合并后乘 sun_spectral_irradiance。单段透射率为指数衰减，解析积分的分母下限为 1e−7。保留相机、LUT、行星和显示变换。

## 提交接口

```text
vec4 compute_inscattering(vec3 ray_origin, vec3 ray_dir, float t_d, out vec4 transmittance)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "沿给定视线做等距中点采样，输出到相机的四波长路径辐亮度并写出终点透射率。分开计算分子与气溶胶的直接入射项，加上已有多重散射近似；每段对恒定消光做解析积分，按到达该段的透射率累加。",
  "context": "ray_dir 已归一化，地心在原点。dt=t_d/float(IN_SCATTERING_STEPS)，高度=length(x)−EARTH_RADIUS，归一化高度再除 ATMOSPHERE_THICKNESS。太阳方向 get_sun_direction(iTime)，散射角余弦用 dot(-ray_dir,sunDir)，查表的天顶余弦用 dot(normalize(x),sunDir)。已有 molecular_phase_function(cosTheta)、aerosol_phase_function(cosTheta)、get_atmosphere_collision_coefficients(h,out aerosolAbs,out aerosolScat,out molecularAbs,out molecularScat,out extinction)，以上光谱量均为 vec4。transmittance_from_lut(iChannel0,zenithCos,hNorm) 给到太阳的透射率，get_multiple_scattering(iChannel0,zenithCos,hNorm,length(x)) 给散射近似。每类散射系数乘以对应相函数和太阳透射率的积再加多散射的组合，两类光源项合并后乘 sun_spectral_irradiance。单段透射率为指数衰减，解析积分的分母下限为 1e−7。保留相机、LUT、行星和显示变换。",
  "callSites": [
    "vec4 L = compute_inscattering(ray_origin, ray_dir, t_d, transmittance);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/msXXDS)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)
