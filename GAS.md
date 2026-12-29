# 燃气研究专项

[图谱首页](README.md) · [在线图谱](https://ethanzaiyu.github.io/zzy-urbanlifeline-atlas/) · [核验与维护](METHOD.md)

按六类研究任务整理 30 项 GitHub 资源，另列两套实验数据库。推荐分表示选用优先级，未逐项安装或复现。代码、数据和模型的使用许可需分别核对。

## 实验数据库

| 数据入口 | 研究用途 | 使用边界 |
| --- | --- | --- |
| [地下管道泄漏与浅层甲烷迁移](https://mavmatrix.uta.edu/ees_datasets/15/) | 利用三组现场尺度实验，对照地下迁移与监测响应 | 复核土壤与环境条件，不能凭单个测点浓度推断漏点 |
| [科罗拉多州立大学 METEC 数据库](https://metec.colostate.edu/curated-dataset/) | 按试验场景核对监测技术的检出率、响应时间和重复性 | 核对试验批次及数据覆盖范围，与 10、11 联用时检查样本是否重复 |

## 建议从三个问题开始

- **巡检报警能否复核？** 用 06 提取疑似异常，按重复巡检、现场核查和维修工单分别记录证据，未核实事件单列。
- **少量测点能否稳定识别异常？** 用 12 比较布点方案，以 09、10 复核定位结果，按独立试验划分验证集。
- **不同设备上的声学特征能否通用？** 用 07、08 做跨设备验证。声学录音不能直接推算压电采能功率，还需管壁振动与带载实验。


## 管网仿真与数字孪生

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 01 | [pandapipes](https://github.com/e2nIEE/pandapipes) | 99 | 用已知负荷校核节点压力和管段流量，核对气体物性、压力基准和单位。 |
| 02 | [GasTranSim.jl](https://github.com/kaarthiksundar/GasTranSim.jl) | 99 | 比较负荷变化前后的瞬态压力，核验时间步长和城镇配气场景适用性。 |
| 03 | [GasNetSim](https://github.com/mhdella/GasNetSim) | 98 | 比较不同气体组分对稳态计算结果的影响。 |
| 04 | [GasModels.jl](https://github.com/lanl-ansi/GasModels.jl) | 97 | 在相同约束下对比稳态优化模型，检查解的可行性。 |
| 05 | [InstationaryGasNetworks](https://github.com/TRR154/InstationaryGasNetworks) | 96 | 结合 GasLib 基准整理动态供需输入，区分输气算例和城镇配气实测。 |

## 泄漏检测与定位

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 06 | [MobileMethaneSurveys](https://github.com/JVF-CSU/MobileMethaneSurveys) | 100 | 复算车载甲烷巡检数据，比较多次巡检的一致性。疑似点需现场复核。 |
| 07 | [GPLA-12](https://github.com/Deep-AI-Application-DAIP/acoustic-leakage-dataset-GPLA-12) | 100 | 用 12 类、684 条声学信号研究泄漏识别。按原始采集批次划分测试集，避免相邻片段跨集合。 |
| 08 | [Gas Pipeline Leakage Data Set](https://github.com/mengdinet/Gas-pipeline-leakage-data-set) | 98 | 通过仓库外链获取超声 MEMS 麦克风录音。先核对采样率和标签，再与 07 做跨设备测试。 |
| 09 | [pyELQ](https://github.com/sede-open/pyELQ) | 100 | 联合气象与浓度观测估计排放源位置及不确定性。地下井室需另行验证扩散假设。 |
| 10 | [DLQ](https://github.com/wsdaniels/DLQ) | 99 | 用 METEC 单源受控释放数据复算检测、定位和定量结果。场站结果不能直接代表城镇埋地管网。 |
| 11 | [CMS Durations](https://github.com/wsdaniels/CMS-durations) | 97 | 根据连续监测记录估计排放持续时间，分析缺测与间歇性响应对事件合并的影响。 |

## 气体扩散与传感器布设

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 12 | [Chama](https://github.com/sandialabs/chama) | 100 | 比较相同预算下不同布点方案的检出率与响应时间，加入设备失效情景复核。 |
| 13 | [GADEN](https://github.com/MAPIRlab/gaden) | 99 | 模拟室内气体扩散与移动感知，比较不同通风条件下的传感器响应。 |
| 14 | [GadenTools](https://github.com/MAPIRlab/GadenTools) | 97 | 用 Python 读取 GADEN 结果，按统一时间轴提取虚拟测点浓度。 |
| 15 | [AutoGDM](https://github.com/tudelft/AutoGDM) | 97 | 批量生成环境与扩散场景，保留几何、边界和随机参数记录。 |
| 16 | [Orebro3DSEN](https://github.com/jburgues/Orebro3DSEN) | 98 | 对比三维传感器阵列的室内实验记录，核对实验气体与传感器选择性后再迁移。 |

## 红外视觉与智能感知

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 17 | [GasSeg](https://github.com/FisherYuuri/GasSeg) | 98 | 评估红外气体分割精度与边缘端延迟。工业场景训练数据需向作者申请。 |
| 18 | [PlumeNet](https://github.com/liyanliang1207/PlumeNet) | 98 | 按背景复杂度评估羽流边界误差。IRGas-20K 完整数据需申请。 |
| 19 | [IIG Dataset](https://github.com/FisherYuuri/The-Industrial-Invisible-Gas-IIG-Dataset) | 97 | 核对专用红外设备、气体种类和采集条件，评估不同场景的误报。 |
| 20 | [Awesome OGI](https://github.com/ProAlize/Awesome-OGI) | 96 | 按光学气体成像任务查找论文、算法和数据，回到原项目核对许可。 |

## 第三方施工与管道保护

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 21 | [CMOT Dataset](https://github.com/XZ-YAN/CMOT-Dataset) | 98 | 用施工视频检验机械跟踪和遮挡恢复，另用道路样本验证。机械出现本身不能判定违规施工。 |
| 22 | [DASCore](https://github.com/DASDAE/dascore) | 98 | 读取分布式光纤记录，统一时间、距离与通道编号，检查缺失和噪声。 |
| 23 | [Pipeline DASGAS](https://github.com/FizaBeg/pipeline_DASGAS) | 94 | 参考时空异常识别与不确定性估计，使用有工单标注的本地事件验证。 |
| 24 | [gprMax](https://github.com/gprMax/gprMax) | 98 | 建立探地雷达正演算例，比较不同土层与管材下的反射特征。 |
| 25 | [P-GPR Dataset](https://github.com/aiiseverything/P-GPR-Dataset) | 95 | 检验管线与钢筋杂波的区分能力。数据来自室内施工环境，需另做市政道路验证。 |

## 事故调查与风险评估

| 编号 | GitHub 项目 | 推荐分 | 建议试验与适用边界 |
| ---: | --- | ---: | --- |
| 26 | [pipestats](https://github.com/ganesko/pipestats) | 98 | 整理美国 PHMSA 事故记录，按年代与管网类型核对字段定义和统计口径。 |
| 27 | [Gas Distribution Incident](https://github.com/Kirity12/Incident-Gas-Distribution-Project) | 95 | 参照配气事故表单复核事故原因分类，单独统计缺失与未知记录。 |
| 28 | [PHMSA Pipeline Risk](https://github.com/kentvalerach/phmsa-pipeline-risk) | 94 | 按时间留出测试集，检查风险排序稳定性。比较事故率时需统一管长等暴露指标。 |
| 29 | [Gas Pipeline Data](https://github.com/mitroe813/gas_pip2data) | 96 | 借鉴在役管道环焊缝检测样本的筛选方法，评估样本选择偏差。 |
| 30 | [FDS](https://github.com/firemodels/fds) | 98 | 研究火灾烟气与热环境。低速流动模型不用于爆炸冲击波计算。 |

<!-- research-links -->

[按研究方向找软件](RESEARCH.md)
