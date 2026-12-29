# 供水研究专项

[图谱首页](README.md) · [在线图谱](https://ethanzaiyu.github.io/zzy-urbanlifeline-atlas/) · [核验与维护](METHOD.md)

按任务选用 30 项软件、论文代码与数据资源。推荐分为选用优先级，未逐一安装或复现。请分别核对代码、数据及依赖的使用许可。

## 从监测数据开始

- **分区流量与工单**　先用 14 和 08 建立正常基线，按分区报告每月误报数、工单匹配率和报警至维修的时间差。
- **压力异常研判**　用 15 比较泄漏与设备故障，再用 03 补充模拟工况，按事件留出测试集。
- **管壁振动与压力波**　参考 13 的[原始实验数据](https://doi.org/10.17632/tbrnp6vrnj.1)，用 20、21 分析采样率和同步偏差。水力仿真不能直接给出压电采能功率。

## 水力仿真与数字孪生

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 01 | [WNTR](https://github.com/USEPA/WNTR) | 100 | 模拟漏损、停水与恢复，按分区比较未满足需水量。 |
| 02 | [EPANET](https://github.com/OpenWaterAnalytics/EPANET) | 100 | 先用已知工况校核节点压力和管段流量，再做水龄分析。 |
| 03 | [EPyT-Flow](https://github.com/WaterFutures/EPyT-Flow) | 100 | 对照泄漏、设备故障与用水变化，生成带事件标签的模拟序列。 |
| 04 | [EPyT](https://github.com/OpenWaterAnalytics/EPyT) | 98 | 用 Python 批量修改需水模式并提取水力计算结果。 |
| 05 | [Gusnet](https://github.com/angusmcb/gusnet) | 98 | 在 QGIS 中连接 WNTR，核查节点、管段与地图要素的对应关系。 |
| 06 | [QGISRed](https://github.com/qgisred/QGISRed) | 95 | 从 GIS 图层构建管网，检查拓扑与模型参数。使用前核对平台及组件依赖。 |

## 漏损检测与定位

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 07 | [LILA](https://github.com/SWN-group-at-TU-Berlin/LILA) | 99 | 对比成对压力测点关系。仓库主要公开泄漏识别部分，邻近测点不等同漏点管段。 |
| 08 | [Vitens DBM](https://github.com/Vitens/DBM) | 98 | 参考水务企业的历史需求预测与动态报警区间，核对原系统依赖。 |
| 09 | [LDIMBenchmark](https://github.com/ldimbenchmark/LDIMBenchmark) | 98 | 统一训练窗口和事件评价规则，比较算法跨数据集表现。 |
| 10 | [Leak Detection with GNN](https://github.com/LucasTomazini/Leak_Detection_in_WDS_with_GNN) | 97 | 复算图神经网络漏损识别与定位，增加按管段留出的测试。 |
| 11 | [EPANET Leak Localization](https://github.com/adeboracris/Epanet_Leak_localization) | 96 | 研究传感器校验对定位的影响，原实现涉及 MATLAB。 |
| 12 | [Leak Localization](https://github.com/jorgeps86/LeakLocalization) | 94 | 建立漏点定位对照，分开统计管段命中率与沿管网距离误差。 |
| 13 | [Water Leak Detection Generalisation](https://github.com/PeterImoniose/water-leak-detection-generalisation) | 98 | 比较按窗口和按管路布局划分样本的差异，排查同源信号泄漏。 |

## 实测数据与科研基准

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 14 | [Leakage Repairs Dataset](https://github.com/KIOS-Research/Leakage-Repairs-Dataset) | 100 | 塞浦路斯真实分区入口流量，间隔 5 分钟。配对维修日志，维修时刻不能直接作为泄漏起点。 |
| 15 | [WDSEventDB](https://github.com/Moazeni-s-Concise-Lab/WDSEventDB) | 100 | 实体试验台数据。分别评价正常、泄漏与传感器故障的混淆情况。 |
| 16 | [BattLeDIM](https://github.com/KIOS-Research/BattLeDIM) | 99 | 用 L-Town 模拟数据和竞赛评分程序对照检测与定位表现。 |
| 17 | [LeakDB](https://github.com/KIOS-Research/LeakDB) | 98 | 跨管网测试合成漏损工况。原评分程序使用 MATLAB。 |
| 18 | [WaterBenchmarkHub](https://github.com/WaterFutures/WaterBenchmarkHub) | 98 | 查找管网基准与数据，保留来源、版本与使用条款。 |
| 19 | [Burst Detection Datasets](https://github.com/ArieleZanfei/generated-datasets-for-burst-detection-in-water-distribution-systems) | 96 | 四组仿真案例，用于比较爆管检测方法的跨工况表现。 |

## 爆管、水锤与管道失效

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 20 | [TSNet](https://github.com/glorialulu/TSNet) | 99 | 用特征线法模拟瞬态压力，比较泵阀操作和爆管引起的波形。研究工具需先校核。 |
| 21 | [GNN Pipe Burst](https://github.com/mwaqar-ust/GNN_pipe_burst) | 99 | 复算 100 Hz 压力仿真示例，评估到时误差与测点数量影响。分钟级记录不适用此示例。 |
| 22 | [Water Pipes Failure Prediction](https://github.com/yingqianzhang/water-pipes-failure-prediction) | 98 | 用荷兰管道失效记录按时间切分，预测未来管段失效风险。 |
| 23 | [LeakDetection](https://github.com/davitens/LeakDetection) | 94 | 比较类别不平衡处理对高风险管段筛选的影响。 |

## 状态估计与传感器布设

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 24 | [GNN Pressure Estimation](https://github.com/DiTEC-project/gnn-pressure-estimation) | 99 | 遮蔽部分压力测点，按节点和用水时段报告压力估计误差。 |
| 25 | [GNN State Estimation](https://github.com/glorialulu/GNN_StateEstimation_WDS) | 98 | 基于管网拓扑估计运行状态，比较测点缺失前后的误差。 |
| 26 | [GCN SE Leakage](https://github.com/marvixvien/GCN_SE_Leakage) | 96 | 检验状态估计残差能否区分需求波动与漏损。 |
| 27 | [WDN Sensor Placement](https://github.com/SECQUOIA/WDN_Sensor_Placement) | 95 | 以图优化方案对照现有布点。仓库已归档，供算法复现参考。 |

## 供水韧性与调度

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 28 | [REWET](https://github.com/snaeimi/REWET) | 98 | 模拟灾后供水恢复，比较不同修复顺序的供水恢复曲线。 |
| 29 | [EPyT-Control](https://github.com/WaterFutures/EPyT-Control) | 97 | 在仿真环境对比调度策略，记录能耗和压力约束违反时长。 |
| 30 | [WF4BWDF](https://github.com/WaterFutures/wf4bwdf) | 97 | 复现用水需求预测竞赛方法，比较工作日和节假日的预测残差。 |

<!-- research-links -->

[按研究方向找软件](RESEARCH.md)
