# 按研究方向找软件

[图谱首页](README.md) · [在线图谱](https://ethanzaiyu.github.io/zzy-urbanlifeline-atlas/) · [桥梁专项](BRIDGES.md) · [更新记录](UPDATES.md)

先按问题选择方向，再看建议的验证方法。精选入口包含软件、数据和算例，完整工具分类另列。跨方向可复用，同一方向按项目链接和名称去重。

- [隧道群多源感知与盲区轨迹重构](#track)
- [隧道火灾、烟气反演与人员疏散](#fire)
- [隧道衬砌病害与变化检测](#lining)
- [桥梁健康监测与运行模态识别](#modal)
- [支座、车桥耦合与疲劳耐久](#bearing)
- [桥梁洪水冲刷与灾害事故调查](#scour)
- [地震响应与生命线韧性](#quake)
- [供水水力、漏损定位与爆管识别](#supply)
- [排水内涝、水位预测与泵站调度](#flood)
- [排水管道病害与三维巡检](#sewer)
- [燃气管网泄漏、扩散与红外监测](#gas)
- [第三方施工扰动与管线事故调查](#dig)
- [传感器布点、同步与稀疏状态重构](#sensing)
- [数据质量诊断、异常预警与设备运维](#quality)
- [双目位移、无人机巡检与点云测量](#vision)
- [压电采能与无源报警样机](#energy)
- [多物理场建模、参数反演与不确定性](#simulation)
- [大模型辅助研判与事故证据检索](#ai)
- [论文、专利、科研复现与工程交付](#paper)

<a name="track"></a>
## 隧道群多源感知与盲区轨迹重构

按车辆划分测试集，分别报告跨镜身份匹配率和不同遮挡时长的位置误差。

**精选入口**　[Tunnel-VReID](https://github.com/ZHU912010/Tunnel-VReID-dataset) · [Roadside Radar](https://github.com/UnivOfAlabama-BittleResearchGroup/roadside-radar) · [LoRFT](https://github.com/YvfanZhu/LoRFT) · [CP-TrajRecon-Opt](https://github.com/Purdue-CART-Lab/CP-TrajRecon-Opt) · [I-24 MOTION](https://github.com/I24-MOTION/I24-postprocessing-lite) · [SUMO](https://github.com/eclipse-sumo/sumo) · [Vehicle MTMC](https://github.com/regob/vehicle_mtmc) · [AIC21-MTMC](https://github.com/LCFractal/AIC21-MTMC) · [TrackEval](https://github.com/JonathonLuiten/TrackEval) · [HAVE-Dataset](https://github.com/sherlockchou86/HAVE-Dataset) · [CAROM Traffic Reconstruction](https://github.com/bobsmis/carom-traffic-reconstruction) · [TUMTraf-V2X](https://github.com/tum-traffic-dataset/tumtraf-v2x) · [CoopDet3D](https://github.com/tum-traffic-dataset/coopdet3d) · [Supervision](https://github.com/roboflow/supervision) · [OpenCV](https://github.com/opencv/opencv) · [ruptures](https://github.com/deepcharles/ruptures)

**完整分类**　[交通荷载与应急调度](topics/traffic.md)

<a name="fire"></a>
## 隧道火灾、烟气反演与人员疏散

用独立试验核对温度和烟层高度，再比较疏散时间与可用安全时间。

**精选入口**　[Tunnel Fire Database](https://github.com/PolyUFire/Tunnel_Fire_Database) · [FDS](https://github.com/firemodels/fds) · [Firemodels EXP](https://github.com/firemodels/exp) · [Prediction of Fire Source in Tunnel](https://github.com/wu-xiqiang/Prediction-of-Fire-Source-in-Tunnel) · [TunnelFire180](https://github.com/dtGaoP/TunnelFireSurrogateModelling) · [FD-Gen](https://github.com/usnistgov/FD-Gen) · [FDSReader](https://github.com/FireDynamics/fdsreader) · [Firemodels OUT](https://github.com/firemodels/out) · [Smokeview](https://github.com/firemodels/smv) · [PROPTI](https://github.com/FireDynamics/propti) · [JuPedSim](https://github.com/PedestrianDynamics/jupedsim) · [OpenFOAM](https://github.com/OpenFOAM/OpenFOAM-dev) · [PyVista](https://github.com/pyvista/pyvista)

**完整分类**　[隧道火灾与疏散](topics/fire.md)

<a name="lining"></a>
## 隧道衬砌病害与变化检测

对齐两期影像，按隧道留出验证，检查接缝和渗水造成的误检。

**精选入口**　[Tunnel Structure Image Data](https://github.com/Kzz1yt/Tunnel_structure_image_data) · [Tunnel200](https://github.com/Qiang-Z/Tunnel200-Dataset_IEEE_TIV) · [Tunnel Bi-Temporal Change Dataset](https://github.com/HuYi0811/Tunnel_Bi-Temporal_Change_Dataset) · [Tunnel Inspection](https://github.com/YuchunHuang/Tunnel_Inspection) · [Tunnel Lining Disease](https://github.com/StreamHXX/Tunnel-lining-disease-image) · [Open3D](https://github.com/isl-org/Open3D) · [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) · [pyOMA2](https://github.com/dagghe/pyOMA2) · [OpenCV](https://github.com/opencv/opencv)

**完整分类**　[无人机巡检与无损检测](topics/inspect.md)

<a name="modal"></a>
## 桥梁健康监测与运行模态识别

对同一段多通道振动分别运行 FDD 与 SSI，检查频率漂移和振型一致性。

**精选入口**　[pyOMA2](https://github.com/dagghe/pyOMA2) · [SciPy](https://github.com/scipy/scipy) · [PyWavelets](https://github.com/PyWavelets/pywt) · [statsmodels](https://github.com/statsmodels/statsmodels)

**完整分类**　[结构健康监测与模态](topics/shm.md) · [桥梁实测与结构基准](topics/data.md)

<a name="bearing"></a>
## 支座、车桥耦合与疲劳耐久

改变支座刚度与车辆速度，比较反力、位移和应力幅。

**精选入口**　[SfePy](https://github.com/sfepy/sfepy) · [FreeCAD](https://github.com/FreeCAD/FreeCAD) · [Elmer FEM](https://github.com/ElmerCSC/elmerfem)

**完整分类**　[桥梁结构与车桥耦合](topics/bridge.md) · [疲劳与结构耐久](topics/fatigue.md)

<a name="scour"></a>
## 桥梁洪水冲刷与灾害事故调查

用洪痕和水位过程校验水动力边界，再结合河床资料评估冲刷。淹没范围不能直接给出冲刷深度。

**精选入口**　[SynxFlow](https://github.com/SynxFlow/SynxFlow) · [SFINCS](https://github.com/Deltares/SFINCS) · [HydroMT-SFINCS](https://github.com/Deltares/hydromt_sfincs) · [ANUGA](https://github.com/anuga-community/anuga_core) · [OpenFOAM](https://github.com/OpenFOAM/OpenFOAM-dev) · [PyVista](https://github.com/pyvista/pyvista) · [FFmpeg](https://github.com/FFmpeg/FFmpeg)

**完整分类**　[风工程与流固耦合](topics/wind.md) · [空间分析与遥感](topics/gis.md)

<a name="quake"></a>
## 地震响应与生命线韧性

由地震动记录计算响应，对比不同损伤情景下的中断时间与服务恢复曲线。

**精选入口**　[OpenQuake](https://github.com/gem/oq-engine) · [ObsPy](https://github.com/obspy/obspy) · [WNTR](https://github.com/USEPA/WNTR) · [REWET](https://github.com/snaeimi/REWET)

**完整分类**　[地震、岩土与区域韧性](topics/quake.md)

<a name="supply"></a>
## 供水水力、漏损定位与爆管识别

先校核正常工况压力，再按独立事件统计漏报、定位距离与报警延迟。

**精选入口**　[WNTR](https://github.com/USEPA/WNTR) · [EPANET](https://github.com/OpenWaterAnalytics/EPANET) · [EPyT-Flow](https://github.com/WaterFutures/EPyT-Flow) · [EPyT](https://github.com/OpenWaterAnalytics/EPyT) · [Gusnet](https://github.com/angusmcb/gusnet) · [QGISRed](https://github.com/qgisred/QGISRed) · [LILA](https://github.com/SWN-group-at-TU-Berlin/LILA) · [Vitens DBM](https://github.com/Vitens/DBM) · [LDIMBenchmark](https://github.com/ldimbenchmark/LDIMBenchmark) · [Leak Detection with GNN](https://github.com/LucasTomazini/Leak_Detection_in_WDS_with_GNN) · [EPANET Leak Localization](https://github.com/adeboracris/Epanet_Leak_localization) · [Leak Localization](https://github.com/jorgeps86/LeakLocalization) · [Water Leak Detection Generalisation](https://github.com/PeterImoniose/water-leak-detection-generalisation) · [Leakage Repairs Dataset](https://github.com/KIOS-Research/Leakage-Repairs-Dataset) · [WDSEventDB](https://github.com/Moazeni-s-Concise-Lab/WDSEventDB) · [BattLeDIM](https://github.com/KIOS-Research/BattLeDIM) · [LeakDB](https://github.com/KIOS-Research/LeakDB) · [WaterBenchmarkHub](https://github.com/WaterFutures/WaterBenchmarkHub) · [Burst Detection Datasets](https://github.com/ArieleZanfei/generated-datasets-for-burst-detection-in-water-distribution-systems) · [TSNet](https://github.com/glorialulu/TSNet) · [GNN Pipe Burst](https://github.com/mwaqar-ust/GNN_pipe_burst) · [Water Pipes Failure Prediction](https://github.com/yingqianzhang/water-pipes-failure-prediction) · [LeakDetection](https://github.com/davitens/LeakDetection) · [GNN Pressure Estimation](https://github.com/DiTEC-project/gnn-pressure-estimation) · [GNN State Estimation](https://github.com/glorialulu/GNN_StateEstimation_WDS) · [GCN SE Leakage](https://github.com/marvixvien/GCN_SE_Leakage) · [WDN Sensor Placement](https://github.com/SECQUOIA/WDN_Sensor_Placement) · [REWET](https://github.com/snaeimi/REWET) · [EPyT-Control](https://github.com/WaterFutures/EPyT-Control) · [WF4BWDF](https://github.com/WaterFutures/wf4bwdf)

**完整分类**　[供排水与内涝](topics/water.md)

<a name="flood"></a>
## 排水内涝、水位预测与泵站调度

按独立降雨事件检验峰值、水位到峰时间、溢流量和泵站能耗。

**精选入口**　[SWMM](https://github.com/USEPA/Stormwater-Management-Model) · [PySWMM](https://github.com/pyswmm/pyswmm) · [SWMManywhere](https://github.com/ImperialCollegeLondon/SWMManywhere) · [GisToSWMM5](https://github.com/AaltoUrbanWater/GisToSWMM5) · [QGIS2SWMM](https://github.com/cfedez/qgis2swmm) · [Pipedream](https://github.com/mdbartos/pipedream) · [ANUGA Drainage](https://github.com/stoiver/anuga_drainage) · [SynxFlow](https://github.com/SynxFlow/SynxFlow) · [SFINCS](https://github.com/Deltares/SFINCS) · [HydroMT-SFINCS](https://github.com/Deltares/hydromt_sfincs) · [ANUGA](https://github.com/anuga-community/anuga_core) · [FloodNet Inundation Model](https://github.com/floodnet-nyc/inundation-model) · [Gravity Sewer OSP](https://github.com/AbrahamPaulJ/gravity-sewer-osp) · [FloodNet NYC](https://github.com/floodnet-nyc/flood-sensor) · [FloodNet NYC Tutorial](https://github.com/mebauer/floodnet-nyc-tutorial) · [GI Sensor Node](https://github.com/kLabUM/GI_Sensor_Node) · [WaterBench WWTP Inflow](https://github.com/DHI/WaterBench-TimeSeries-WWTPINflow) · [HydroGNN](https://github.com/ImaneELGHABI/HydroGNN_release) · [GNN-UDS](https://github.com/Zhiyu014/GNN-UDS) · [SWMM GNN](https://github.com/alextremo0205/SWMM_GNN_Repository_Paper_version) · [pySTEPS](https://github.com/pySTEPS/pysteps) · [MARL-UDS](https://github.com/Zhiyu014/MARL-UDS) · [pystorms](https://github.com/kLabUM/pystorms) · [Koopman Emulator RL](https://github.com/DantEzio/Koopman-Emulator-RL) · [LBCsewer](https://github.com/stroutm/LBCsewer) · [OpenSWMM Gymnasium](https://github.com/HydroCouple/openswmm.gymnasium)

<a name="sewer"></a>
## 排水管道病害与三维巡检

按管段划分训练与验证数据，核查缺陷类别、里程定位和重复检出。

**精选入口**　[ETDNet](https://github.com/THUSIGSICLAB/ETDNet) · [S3DSS-PointNeXt](https://github.com/DLUT-lmh/S3DSS-PointNeXt) · [Sewer Defects](https://github.com/Co-UDlabs/sewer_defects) · [Sewer Pipeline Defect Identification](https://github.com/fangxu622/Sewer-Pipeline-Defect-Identification) · [OpenCV](https://github.com/opencv/opencv) · [Open3D](https://github.com/isl-org/Open3D)

<a name="gas"></a>
## 燃气管网泄漏、扩散与红外监测

分别检验浓度预测、源位置误差和红外检出率，记录风场与传感器条件。

**精选入口**　[pandapipes](https://github.com/e2nIEE/pandapipes) · [GasTranSim.jl](https://github.com/kaarthiksundar/GasTranSim.jl) · [GasNetSim](https://github.com/mhdella/GasNetSim) · [GasModels.jl](https://github.com/lanl-ansi/GasModels.jl) · [InstationaryGasNetworks](https://github.com/TRR154/InstationaryGasNetworks) · [MobileMethaneSurveys](https://github.com/JVF-CSU/MobileMethaneSurveys) · [GPLA-12](https://github.com/Deep-AI-Application-DAIP/acoustic-leakage-dataset-GPLA-12) · [Gas Pipeline Leakage Data Set](https://github.com/mengdinet/Gas-pipeline-leakage-data-set) · [pyELQ](https://github.com/sede-open/pyELQ) · [DLQ](https://github.com/wsdaniels/DLQ) · [CMS Durations](https://github.com/wsdaniels/CMS-durations) · [Chama](https://github.com/sandialabs/chama) · [GADEN](https://github.com/MAPIRlab/gaden) · [GadenTools](https://github.com/MAPIRlab/GadenTools) · [AutoGDM](https://github.com/tudelft/AutoGDM) · [Orebro3DSEN](https://github.com/jburgues/Orebro3DSEN) · [GasSeg](https://github.com/FisherYuuri/GasSeg) · [PlumeNet](https://github.com/liyanliang1207/PlumeNet) · [IIG Dataset](https://github.com/FisherYuuri/The-Industrial-Invisible-Gas-IIG-Dataset) · [Awesome OGI](https://github.com/ProAlize/Awesome-OGI) · [FDS](https://github.com/firemodels/fds)

<a name="dig"></a>
## 第三方施工扰动与管线事故调查

按施工事件对齐视频、振动和管线位置，评估非施工振动造成的误报。

**精选入口**　[CMOT Dataset](https://github.com/XZ-YAN/CMOT-Dataset) · [DASCore](https://github.com/DASDAE/dascore) · [Pipeline DASGAS](https://github.com/FizaBeg/pipeline_DASGAS) · [gprMax](https://github.com/gprMax/gprMax) · [P-GPR Dataset](https://github.com/aiiseverything/P-GPR-Dataset) · [pipestats](https://github.com/ganesko/pipestats) · [Gas Distribution Incident](https://github.com/Kirity12/Incident-Gas-Distribution-Project) · [PHMSA Pipeline Risk](https://github.com/kentvalerach/phmsa-pipeline-risk) · [Gas Pipeline Data](https://github.com/mitroe813/gas_pip2data) · [QGIS](https://github.com/qgis/QGIS) · [ruptures](https://github.com/deepcharles/ruptures) · [FFmpeg](https://github.com/FFmpeg/FFmpeg)

<a name="sensing"></a>
## 传感器布点、同步与稀疏状态重构

固定传感器预算，留出未参与布点的测点比较重构误差。

**精选入口**　[GNN Pressure Estimation](https://github.com/DiTEC-project/gnn-pressure-estimation) · [GNN State Estimation](https://github.com/glorialulu/GNN_StateEstimation_WDS) · [GCN SE Leakage](https://github.com/marvixvien/GCN_SE_Leakage) · [WDN Sensor Placement](https://github.com/SECQUOIA/WDN_Sensor_Placement) · [Gravity Sewer OSP](https://github.com/AbrahamPaulJ/gravity-sewer-osp) · [Chama](https://github.com/sandialabs/chama)

**完整分类**　[布点与同步采集](topics/placement.md) · [反演、降阶与优化](topics/inverse.md)

<a name="quality"></a>
## 数据质量诊断、异常预警与设备运维

回放缺测、漂移和时钟错位，按设备统计每天误报次数。

**精选入口**　[DuckDB](https://github.com/duckdb/duckdb) · [Polars](https://github.com/pola-rs/polars) · [ruptures](https://github.com/deepcharles/ruptures) · [Apache IoTDB](https://github.com/apache/iotdb) · [Grafana](https://github.com/grafana/grafana) · [Node-RED](https://github.com/node-red/node-red)

**完整分类**　[传感器质量与异常](topics/quality.md) · [物联网、告警与设备管理](topics/iot.md)

<a name="vision"></a>
## 双目位移、无人机巡检与点云测量

用已知位移或控制点核对尺度，并按距离报告误差。

**精选入口**　[OpenCV](https://github.com/opencv/opencv) · [Open3D](https://github.com/isl-org/Open3D) · [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) · [Supervision](https://github.com/roboflow/supervision)

**完整分类**　[双目视觉与位移测量](topics/vision.md) · [无人机巡检与无损检测](topics/inspect.md) · [摄影测量与点云](topics/cloud.md) · [BIM 与数字孪生](topics/bim.md)

<a name="energy"></a>
## 压电采能与无源报警样机

由实测振动谱选择激励，比较不同负载下整流后的可用能量与触发时间。

**精选入口**　[SfePy](https://github.com/sfepy/sfepy) · [FreeCAD](https://github.com/FreeCAD/FreeCAD) · [Elmer FEM](https://github.com/ElmerCSC/elmerfem) · [KiCad](https://github.com/KiCad/kicad-source-mirror) · [ESP-IDF](https://github.com/espressif/esp-idf)

**完整分类**　[压电俘能与低功耗硬件](topics/energy.md) · [参数化 CAD 与工程制图](topics/cad.md)

<a name="simulation"></a>
## 多物理场建模、参数反演与不确定性

先验证网格收敛，再以独立工况检验反演参数。

**精选入口**　[SfePy](https://github.com/sfepy/sfepy) · [OpenFOAM](https://github.com/OpenFOAM/OpenFOAM-dev) · [Elmer FEM](https://github.com/ElmerCSC/elmerfem) · [PyVista](https://github.com/pyvista/pyvista)

**完整分类**　[有限元与多物理场](topics/fem.md) · [网格与仿真后处理](topics/mesh.md) · [数值计算与统计](topics/science.md) · [反演、降阶与优化](topics/inverse.md)

<a name="ai"></a>
## 大模型辅助研判与事故证据检索

用脱敏历史案例检查引文能否回到原始记录，单列证据不足时的误判。

**精选入口**　[Docling](https://github.com/docling-project/docling) · [PyTorch](https://github.com/pytorch/pytorch) · [scikit-learn](https://github.com/scikit-learn/scikit-learn) · [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) · [GROBID](https://github.com/grobidOrg/grobid) · [MLX-LM](https://github.com/ml-explore/mlx-lm) · [llama.cpp](https://github.com/ggml-org/llama.cpp) · [Qdrant](https://github.com/qdrant/qdrant)

**完整分类**　[本地 AI 与科研应用](topics/local.md) · [文献、专利检索与文档解析](topics/library.md)

<a name="paper"></a>
## 论文、专利、科研复现与工程交付

保存检索式、数据版本、环境和绘图脚本，复算图表并核对来源。

**精选入口**　[Docling](https://github.com/docling-project/docling) · [FreeCAD](https://github.com/FreeCAD/FreeCAD) · [Codex](https://github.com/openai/codex) · [Zotero](https://github.com/zotero/zotero) · [Marimo](https://github.com/marimo-team/marimo) · [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) · [GROBID](https://github.com/grobidOrg/grobid) · [Quarto](https://github.com/quarto-dev/quarto-cli) · [DVC](https://github.com/treeverse/dvc) · [Matplotlib](https://github.com/matplotlib/matplotlib) · [uv](https://github.com/astral-sh/uv) · [ONLYOFFICE](https://github.com/ONLYOFFICE/DesktopEditors) · [Pandoc](https://github.com/jgm/pandoc) · [Syncthing](https://github.com/syncthing/syncthing) · [Restic](https://github.com/restic/restic) · [RustDesk](https://github.com/rustdesk/rustdesk) · [FFmpeg](https://github.com/FFmpeg/FFmpeg)

**完整分类**　[论文、专利与科研 Skills](topics/papers.md) · [文献、专利检索与文档解析](topics/library.md) · [学术绘图与成果输出](topics/write.md) · [科研复现与工程交付](topics/repro.md)
