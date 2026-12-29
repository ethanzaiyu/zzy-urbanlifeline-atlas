# 排水研究专项

[图谱首页](README.md) · [在线图谱](https://ethanzaiyu.github.io/zzy-urbanlifeline-atlas/) · [核验与维护](METHOD.md)

按六类研究任务整理 30 项软件、论文代码与数据资源。推荐分表示选用优先级，项目未逐一安装复现。代码、数据和模型许可请分别核对。调度策略限于仿真研究，现场应用前需独立验证。

## 实测基准 · 丹麦 Bellinge

[数据论文与下载入口](https://essd.copernicus.org/articles/13/4779/2021/) · [SWMM 示例](https://github.com/eWaterCycle/ewatercycle-swmm)

Bellinge 以合流制排水为主，研究区约 1.7 平方公里。2010—2020 年间最长约 10 年的记录涵盖 13 台液位计、1 台流量计、1 台位置传感器、4 台功率传感器、3 台雨量计和两部雷达的降雨资料，并提供 SWMM 和 MIKE URBAN 模型。不同测点的有效时段需逐一核对。本数据集单列，不计入下方 30 项。

## 建议从三个问题开始

- **少装几台液位计会漏掉哪些异常？** 用 13 比较布点方案，用 18 重构未观测水位，按整场降雨留出实测记录，比较峰值误差、峰现时间差和超阈漏报率。
- **下穿隧道入口何时开始积水？** 用 02 生成降雨与泵站情景，用 07 模拟倒灌，结合现场水深记录核对起涨和退水时间。
- **同一处病害是否被重复报警？** 用 27 检测、29 测量、30 合并相邻帧结果，按管段和里程复核。


## 管网水力仿真与建模

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 01 | [SWMM](https://github.com/USEPA/Stormwater-Management-Model) | 100 | 对照降雨、节点水位和溢流过程，先检查水量平衡。 |
| 02 | [PySWMM](https://github.com/pyswmm/pyswmm) | 100 | 批量改变降雨、堵塞和泵站工况，记录峰值水深和超载历时。 |
| 03 | [SWMManywhere](https://github.com/ImperialCollegeLondon/SWMManywhere) | 99 | 在缺少管线资料时生成合成管网，实际工程应用前核对拓扑、管径与高程。 |
| 04 | [GisToSWMM5](https://github.com/AaltoUrbanWater/GisToSWMM5) | 97 | 从 GIS 图层构建模型，抽查汇水分区与出口连接。 |
| 05 | [QGIS2SWMM](https://github.com/cfedez/qgis2swmm) | 96 | 在 QGIS 中绘制并导出管网，核对坐标系、单位和节点编号。 |
| 06 | [Pipedream](https://github.com/mdbartos/pipedream) | 98 | 在相同边界下与 SWMM 对照，比较水位过程和计算耗时。 |

## 城市内涝与地表积水

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 07 | [ANUGA Drainage](https://github.com/stoiver/anuga_drainage) | 100 | 耦合地表二维流动与地下一维管网，检查井口双向交换量和总水量守恒。 |
| 08 | [SynxFlow](https://github.com/SynxFlow/SynxFlow) | 99 | 测试高性能淹没模拟，比较不同网格下的最大积水深度与计算时间。 |
| 09 | [SFINCS](https://github.com/Deltares/SFINCS) | 99 | 研究强降雨与下游高水位叠加，比较各情景的淹没范围。 |
| 10 | [HydroMT-SFINCS](https://github.com/Deltares/hydromt_sfincs) | 97 | 自动整理地形和边界输入，保留数据版本与高程基准。 |
| 11 | [ANUGA](https://github.com/anuga-community/anuga_core) | 98 | 复算二维浅水算例，检验道路低点与地表汇流路径。 |
| 12 | [FloodNet Inundation Model](https://github.com/floodnet-nyc/inundation-model) | 97 | 从低洼点估计积水深度，用独立测点检查空间外推误差。 |

## 监测与传感器布设

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 13 | [Gravity Sewer OSP](https://github.com/AbrahamPaulJ/gravity-sewer-osp) | 99 | 固定液位计预算，对比七种布点算法和四类目标，复核对本地管网的适用性。 |
| 14 | [FloodNet NYC](https://github.com/floodnet-nyc/flood-sensor) | 99 | 参考积水传感器制作、部署与维护资料，制定安装和现场校验清单。 |
| 15 | [FloodNet NYC Tutorial](https://github.com/mebauer/floodnet-nyc-tutorial) | 98 | 从纽约街道实测记录提取积水起止、峰值与退水时间，检查缺测。 |
| 16 | [GI Sensor Node](https://github.com/kLabUM/GI_Sensor_Node) | 96 | 参考雨洪监测节点的电路、物料与装配资料，评估维护需求。 |
| 17 | [WaterBench WWTP Inflow](https://github.com/DHI/WaterBench-TimeSeries-WWTPINflow) | 98 | 用丹麦污水厂小时级实测进水数据建立预测基线，区分实测气象与预报输入。 |

## 人工智能与水位预测

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 18 | [HydroGNN](https://github.com/ImaneELGHABI/HydroGNN_release) | 100 | 以少量液位计重构全网水位，分别报告未布点节点和实测留出点的误差。部分网络资料需申请。 |
| 19 | [GNN-UDS](https://github.com/Zhiyu014/GNN-UDS) | 99 | 比较水力代理模型与原求解器的运行时间、洪峰误差和外推表现。 |
| 20 | [SWMM GNN](https://github.com/alextremo0205/SWMM_GNN_Repository_Paper_version) | 98 | 测量自回归预测的误差累积，按降雨事件与管网分别留出测试集。 |
| 21 | [pySTEPS](https://github.com/pySTEPS/pysteps) | 98 | 将雷达降雨集合预报接入排水模型，评价不同提前量下的超阈概率。 |

## 泵站调度与智能控制

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 22 | [MARL-UDS](https://github.com/Zhiyu014/MARL-UDS) | 98 | 复现多智能体协同调度，比较合流制溢流量和地面积水变化。 |
| 23 | [pystorms](https://github.com/kLabUM/pystorms) | 98 | 在相同降雨情景下比较规则控制与学习算法，统一评价指标。 |
| 24 | [Koopman Emulator RL](https://github.com/DantEzio/Koopman-Emulator-RL) | 96 | 在代理模型上训练策略，回到原水力模型复测性能。 |
| 25 | [LBCsewer](https://github.com/stroutm/LBCsewer) | 95 | 比较合流制系统的流量调节与水质控制效果。 |
| 26 | [OpenSWMM Gymnasium](https://github.com/HydroCouple/openswmm.gymnasium) | 96 | 联合比较设施投资与运行策略，建立成本和溢流控制效果对照表。 |

## 管道病害与智能巡检

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 27 | [ETDNet](https://github.com/THUSIGSICLAB/ETDNet) | 99 | 用 SEDD 图像评估裂缝、树根侵入与沉积检测，单列无缺陷图像的误报率。 |
| 28 | [S3DSS-PointNeXt](https://github.com/DLUT-lmh/S3DSS-PointNeXt) | 98 | 分别评估合成与实验室实扫点云的分割效果，现场管道另做验证。 |
| 29 | [Sewer Defects](https://github.com/Co-UDlabs/sewer_defects) | 98 | 对管道 CCTV 画面进行标定和缺陷尺寸估计，用已知尺寸的参照物核对误差。 |
| 30 | [Sewer Pipeline Defect Identification](https://github.com/fangxu622/Sewer-Pipeline-Defect-Identification) | 96 | 将连续视频帧的报警合并为病害事件，按管段统计误报和漏检。 |

<!-- research-links -->

[按研究方向找软件](RESEARCH.md)
