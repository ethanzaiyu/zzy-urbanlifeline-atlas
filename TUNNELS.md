# 隧道研究专题

[返回首页](README.md) · [科研 TOP 50](TOP50.md) · [实战路线](ROUTES.md)　｜　2027 研究选题 · 2026-12-29 整理

[01–15 云南隧道群](#traffic)　·　[16–28 隧道火灾](#fire)　·　[29–36 结构巡检](#inspection)　·　[两项研究如何衔接](#joint)

按研究任务组织 36 项资源。编号便于引用，推荐分沿用个人选用优先级。项目名直达 GitHub。部分数据另需申请或经网盘获取，仓库可访问不代表数据已下载、代码已复现或允许再分发。请分别核对代码、数据、模型和服务条款。

<a name="traffic"></a>

## 01–15　云南省级课题 · 隧道群多源感知与盲区轨迹重构

**先把身份匹配与位置恢复分开验证。** 用 01、07、09 检查跨镜头后是否仍为同一辆车。再用 05、06 遮蔽已知轨迹，按盲区长度与车速报告位置误差中位数、95 分位数和重构失败率。用 02 和 04 对照多源融合方法。

建议分别测试仅使用上游信息的实时预测，以及允许使用下游观测的事后重构。按隧道或日期划分训练和测试数据，避免同一车辆的相邻片段跨集合。

| 编号 | 项目 | 分 | 资源类型 | 建议试验与限制 |
| ---: | --- | ---: | --- | --- |
| 01 | [Tunnel-VReID](https://github.com/ZHU912010/Tunnel-VReID-dataset) | 100 | 实拍图像·网盘 | 用秦岭三座隧道的 1,000 对车辆身份样本测试跨镜匹配。身份配对无法直接给出盲区位置误差。 |
| 02 | [Roadside Radar](https://github.com/UnivOfAlabama-BittleResearchGroup/roadside-radar) | 100 | 代码与实测样本 | 用一小时原始雷达记录复算目标关联，与随附融合结果比较断轨率和重复轨迹数。融合结果仍需独立验证。 |
| 03 | [LoRFT](https://github.com/YvfanZhu/LoRFT) | 99 | 基准·视频需申请 | 比较有无道路几何约束时的远场轨迹误差。单镜头图像平面结果不能直接当作跨镜头米制误差。 |
| 04 | [CP-TrajRecon-Opt](https://github.com/Purdue-CART-Lab/CP-TrajRecon-Opt) | 99 | 论文代码 | 改变协同感知覆盖率，与匀速外推、线性插值比较。记录各算法是否使用下游观测。 |
| 05 | [I-24 MOTION](https://github.com/I24-MOTION/I24-postprocessing-lite) | 98 | 实测轨迹处理 | 从[数据教程](https://github.com/I24-MOTION/data_tutorial)选连续轨迹，遮蔽不同长度路段。开放道路结果需在隧道内复核。 |
| 06 | [SUMO](https://github.com/eclipse-sumo/sumo) | 99 | 交通仿真 | 生成不同流量、坡度和停车位置下的车辆轨迹，保留未遮蔽的仿真真值。 |
| 07 | [Vehicle MTMC](https://github.com/regob/vehicle_mtmc) | 98 | 跟踪代码 | 先做单镜头跟踪，再按相邻摄像机匹配，统计车辆身份切换。 |
| 08 | [AIC21-MTMC](https://github.com/LCFractal/AIC21-MTMC) | 97 | 竞赛方案 | 研究跨镜时空约束，单独测试外观相似车辆和拥堵工况。 |
| 09 | [TrackEval](https://github.com/JonathonLuiten/TrackEval) | 98 | 评估工具 | 用 HOTA、IDF1 评估跟踪质量，另报米制位置误差和未匹配比例。 |
| 10 | [HAVE-Dataset](https://github.com/sherlockchou86/HAVE-Dataset) | 98 | 视频目录·获取待核 | 筛选隧道停车、逆行、烟火和拥堵片段。完整下载入口待确认，真实与模拟烟火需分组。 |
| 11 | [CAROM Traffic Reconstruction](https://github.com/bobsmis/carom-traffic-reconstruction) | 96 | 仿真与回放 | 用多相机标定和统一时间戳复查跨镜轨迹，独立真值仅用于评价。 |
| 12 | [TUMTraf-V2X](https://github.com/tum-traffic-dataset/tumtraf-v2x) | 96 | 车路协同基准 | 检查路侧与车载坐标变换，评估某一路观测缺失时的性能变化。 |
| 13 | [CoopDet3D](https://github.com/tum-traffic-dataset/coopdet3d) | 95 | 三维检测 | 对比单端与协同检测，单列大型车辆遮挡条件下的召回率。 |
| 14 | [Supervision](https://github.com/roboflow/supervision) | 95 | 视觉工具 | 叠加车辆编号、车道线和计数区域，逐帧定位漏检或误匹配。 |
| 15 | [OpenCV](https://github.com/opencv/opencv) | 95 | 标定与测量 | 用独立控制点检验像素到道路坐标的转换。弯坡路段分段检验。 |

<a name="fire"></a>

## 16–28　中科大开放课题方向 · 隧道火灾与烟气蔓延

**先复算一个公开工况。** 从 [Memorial Tunnel 606A](https://github.com/firemodels/fds/blob/master/Validation/Memorial_Tunnel/FDS_Input_Files/Test_606A.fds) 或 [CSTB Test 27](https://github.com/firemodels/fds/blob/master/Validation/CSTB_Tunnel/FDS_Input_Files/CSTB_Tunnel_Test_27.fds) 开始，用 22 读取本地结果，与 18 的实验记录、23 的官方计算结果分别对照。统一时间零点、单位和测点位置后，再比较峰值温升与到达时间。

如果研究火源反演，先复算 19，再比较测点减少、连续缺测与噪声的影响。按完整火灾工况留出测试集，避免同一工况的时间切片同时用于训练和验证。

| 编号 | 项目 | 分 | 资源类型 | 建议试验与限制 |
| ---: | --- | ---: | --- | --- |
| 16 | [Tunnel Fire Database](https://github.com/PolyUFire/Tunnel_Fire_Database) | 100 | 实验汇编与示例 | 从六份主题表及演示代码入手，按实验来源和缩尺比例整理可比变量。 |
| 17 | [FDS](https://github.com/firemodels/fds) | 100 | 火灾仿真 | 复算隧道验证工况，记录软件版本、网格、火源曲线、通风边界与测点位置。 |
| 18 | [Firemodels EXP](https://github.com/firemodels/exp) | 100 | 实验数据 | 检索 Memorial_Tunnel、CSTB_Tunnel、FHWA_Tunnel、Arup_Tunnel 及 SWJTU_Tunnels，核对工况编号与测点。 |
| 19 | [Prediction of Fire Source in Tunnel](https://github.com/wu-xiqiang/Prediction-of-Fire-Source-in-Tunnel) | 99 | 仿真数据与代码 | 复算 LSTM 火源识别示例，逐步减少测点，评估定位误差与失效比例的关系。 |
| 20 | [TunnelFire180](https://github.com/dtGaoP/TunnelFireSurrogateModelling) | 99 | 仿真数据·网盘 | 比较坡度、风速、火源位置和功率对温度场的影响。横向仅一层网格，训练与推理代码待发布。 |
| 21 | [FD-Gen](https://github.com/usnistgov/FD-Gen) | 99 | 输入生成 | 批量生成 FDS 输入文件，保存参数表，抽查组合是否符合物理约束。 |
| 22 | [FDSReader](https://github.com/FireDynamics/fdsreader) | 99 | 结果读取 | 用 Python 提取切片和测点时程，先与单个工况的原始输出核对。 |
| 23 | [Firemodels OUT](https://github.com/firemodels/out) | 98 | 验证计算结果 | 按相同工况比较本地复算与官方输出，实验参照另取第 18 项。 |
| 24 | [Smokeview](https://github.com/firemodels/smv) | 98 | 可视化 | 回放烟气传播，对照探测器时程检查烟气首次到达位置与时间。 |
| 25 | [PROPTI](https://github.com/FireDynamics/propti) | 97 | 参数反演 | 在一组工况标定参数，预留不同通风条件的独立工况验证。 |
| 26 | [JuPedSim](https://github.com/PedestrianDynamics/jupedsim) | 97 | 行人仿真 | 比较不同初始人群分布下的疏散时间。烟气影响与车辆载客量需要另行建模。 |
| 27 | [OpenFOAM](https://github.com/OpenFOAM/OpenFOAM-dev) | 96 | 流体计算 | 先复算冷态通风的风速分布，再评估局部流场对边界条件的敏感性。 |
| 28 | [PyVista](https://github.com/pyvista/pyvista) | 95 | 科学绘图 | 将温度场与速度场转换到统一坐标，用相同色标比较工况。 |

<a name="inspection"></a>

## 29–36　研究延伸 · 结构监测与智能巡检

**从单次检出到多期变化。** 用 29、30 建立病害误判清单，用 31 区分真实变化与成像差异。保留里程、构件编号、采集日期和配准误差，方便与 34、35 对接。

| 编号 | 项目 | 分 | 资源类型 | 建议试验与限制 |
| ---: | --- | ---: | --- | --- |
| 29 | [Tunnel Structure Image Data](https://github.com/Kzz1yt/Tunnel_structure_image_data) | 98 | 实拍图像 | 对比原始、曝光增强与车载图像中渗漏水、路面裂缝和边沟病害的检出率。 |
| 30 | [Tunnel200](https://github.com/Qiang-Z/Tunnel200-Dataset_IEEE_TIV) | 96 | 标注图像·网盘 | 用 200 张含接缝的衬砌图像，单独统计施工缝被错判为裂缝的比例。 |
| 31 | [Tunnel Bi-Temporal Change Dataset](https://github.com/HuYi0811/Tunnel_Bi-Temporal_Change_Dataset) | 98 | 双时相标注 | 分别报告 22 对真实与 500 对合成样本上的变化检测结果，检查配准误差影响。 |
| 32 | [Tunnel Inspection](https://github.com/YuchunHuang/Tunnel_Inspection) | 97 | 实测资料 | 研究线阵相机与激光测距设备的联合标定。仓库说明配套实验代码待上传。 |
| 33 | [Tunnel Lining Disease](https://github.com/StreamHXX/Tunnel-lining-disease-image) | 94 | 螺栓图像 | 检验衬砌螺栓腐蚀识别，区分锈蚀、污渍和阴影。 |
| 34 | [Open3D](https://github.com/isl-org/Open3D) | 97 | 点云处理 | 用稳定区进行多期配准，先估计配准残差，再解释断面形变。 |
| 35 | [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | 95 | BIM 数据 | 将构件编号、里程、病害照片和历次检查记录关联到 IFC 对象。 |
| 36 | [pyOMA2](https://github.com/dagghe/pyOMA2) | 93 | 运行模态分析 | 有同步多通道振动记录时，比较不同交通激励下的识别稳定性，核查环境与边界条件。 |

<a name="joint"></a>

## 两项研究如何衔接

**在烟气遮挡摄像机后，车辆位置的不确定性会怎样影响滞留风险估计？**

1. 用 SUMO 生成带位置真值的停车和排队场景，改变摄像机失效时间，比较有无雷达补充时的轨迹误差。
2. 将 FDS 输出与车辆轨迹统一到隧道里程和时间坐标，依据独立标定的能见度与识别率关系模拟观测缺失。
3. 分段报告可能受影响的车辆数及其不确定范围。估计人员暴露还需载客量、离车时间和疏散行为数据。仿真结果用于研究验证，现场决策需另行验证。

<!-- research-links -->

[按研究方向找软件](RESEARCH.md)
