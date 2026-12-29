# 2026 科研开源项目 TOP 50

[返回图谱](README.md) · [实战路线](ROUTES.md) · [核验与维护](METHOD.md)　｜　2026-12-29

面向桥梁监测、城市生命线与压电采能研究的个人选用顺序。分数表示主观优先级，未做统一性能测试。评价权重为研究匹配度 30%、论文与专利潜力 25%、工程应用 15%、效率 15%、扩展能力 10%、硬件适配 5%。

## 从手头任务开始

| 任务 | 推荐顺序 | 首个可核查的结果 |
| --- | --- | --- |
| 实桥振动分析 | DuckDB → SciPy → pyOMA2 | 一张附采样参数、频率及振型对照的复算表 |
| 压电采能设计 | FreeCAD → SfePy → KiCad | 一组结构参数对应的电压频响曲线。输出功率另需负载模型和实验标定 |
| 洪水事故调查 | QGIS → ANUGA → OpenFOAM | 桥位水深、流速与局部绕流的工况对照 |
| 隧道盲区跟踪 | SUMO → OpenCV → Supervision | 用仿真真值与标注视频分别检查轨迹误差和身份切换 |
| 论文证据整理 | Zotero → Docling → Quarto | 一份可回查原文页码并重新生成图表的研究报告 |

专题独立于主目录。项目名直达 GitHub 仓库或镜像。软件、模型、数据及云服务的授权范围需分别核对。

## 1–10　核心科研工具

| 排名 | 项目 | 推荐分 | 建议先做的任务 |
| ---: | --- | ---: | --- |
| 1 | [pyOMA2](https://github.com/dagghe/pyOMA2) | 100 | 用同一段多通道加速度记录比较 FDD 与 SSI 的频率和振型，检查跨时段稳定性。 |
| 2 | [SfePy](https://github.com/sfepy/sfepy) | 100 | 从[基底激励压电算例](https://sfepy.org/doc-devel/examples/multi_physics-piezo_elastodynamic.html)起步，比较梁厚变化对共振频率和电极电势的影响。 |
| 3 | [DuckDB](https://github.com/duckdb/duckdb) | 100 | 直接查询分月保存的 Parquet 文件，按桥、测点和日期统计缺测率与重复记录。 |
| 4 | [Docling](https://github.com/docling-project/docling) | 99.9 | 把论文和规范解析为结构化文档，抽查跨页表格、公式和原文页码。 |
| 5 | [QGIS](https://github.com/qgis/QGIS) | 99.9 | 叠加桥位、河网和洪水范围，按行政区导出受影响桥梁清单。 |
| 6 | [FreeCAD](https://github.com/FreeCAD/FreeCAD) | 99.8 | 用尺寸参数驱动支座和采能器模型，生成装配检查图与专利附图底稿。 |
| 7 | [Codex](https://github.com/openai/codex) | 99.8 | 把重复的数据核查步骤写成脚本，配套小样本测试，人工复核代码和结果。开源范围限仓库代码。 |
| 8 | [SciPy](https://github.com/scipy/scipy) | 99.7 | 对振动数据滤波并估计功率谱，记录采样率、窗长和频率分辨率。 |
| 9 | [Zotero](https://github.com/zotero/zotero) | 99.7 | 按研究问题整理文献、批注与 DOI，写作时回查结论对应的原文。 |
| 10 | [OpenCV](https://github.com/opencv/opencv) | 99.6 | 先做相机标定与画面稳像，再用固定参照物估计构件位移。 |

## 11–20　结构分析与科学计算

| 排名 | 项目 | 推荐分 | 建议先做的任务 |
| ---: | --- | ---: | --- |
| 11 | [Polars](https://github.com/pola-rs/polars) | 99.5 | 批量清洗异构测点表，统一时区、单位和测点编号，输出分区数据。 |
| 12 | [PyTorch](https://github.com/pytorch/pytorch) | 99.4 | 训练时序异常识别模型，按桥梁或时间划分训练集与测试集，避免数据泄漏。 |
| 13 | [ruptures](https://github.com/deepcharles/ruptures) | 99.3 | 定位基线突变日期，与检修、换传感器和施工记录交叉核对。 |
| 14 | [OpenFOAM](https://github.com/OpenFOAM/OpenFOAM-dev) | 99.2 | 比较不同流速下的桥墩绕流和床面剪应力。冲刷深度还需泥沙输移与床面演化模型。 |
| 15 | [PyWavelets](https://github.com/PyWavelets/pywt) | 99.1 | 从冲击响应中提取多尺度瞬态特征，与车辆正常过桥信号对照。 |
| 16 | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | 99.0 | 建立异常分类基线，分别报告误报率、漏报率和跨桥泛化表现。 |
| 17 | [Elmer FEM](https://github.com/ElmerCSC/elmerfem) | 98.9 | 复算多物理场有限元算例，检查材料参数、边界条件与网格收敛性。 |
| 18 | [PyVista](https://github.com/pyvista/pyvista) | 98.8 | 以相同色标展示不同工况的位移场，标出变形放大倍数。 |
| 19 | [statsmodels](https://github.com/statsmodels/statsmodels) | 98.7 | 拟合温度与应变的滞后关系，检查残差中的季节性与自相关。 |
| 20 | [Marimo](https://github.com/marimo-team/marimo) | 98.6 | 把滤波参数、图表和结论放进同一份交互笔记，方便同行复算。 |

## 21–30　防灾减灾与城市生命线

| 排名 | 项目 | 推荐分 | 建议先做的任务 |
| ---: | --- | ---: | --- |
| 21 | [FDS](https://github.com/firemodels/fds) | 98.5 | 改变通风条件，比较隧道火灾烟层高度和测点温度时程。 |
| 22 | [SUMO](https://github.com/eclipse-sumo/sumo) | 98.4 | 生成带真值的车辆轨迹，遮去指定区段，评估盲区轨迹重建误差。 |
| 23 | [OpenQuake](https://github.com/gem/oq-engine) | 98.3 | 结合地震危险性、桥梁暴露数据及易损性模型，估计区域损失分布。 |
| 24 | [ANUGA](https://github.com/anuga-community/anuga_core) | 98.2 | 模拟洪水淹没范围、桥位水深和流速过程，提取局部模型的边界条件。 |
| 25 | [SWMM](https://github.com/USEPA/Stormwater-Management-Model) | 98.1 | 比较设计暴雨下各节点的溢流量与管网超载时长。 |
| 26 | [EPANET](https://github.com/OpenWaterAnalytics/EPANET) | 98.0 | 设置不同泄漏位置和流量，比较压力测点对泄漏的敏感性。 |
| 27 | [ObsPy](https://github.com/obspy/obspy) | 97.9 | 核对地震波形的采样率、时间戳和仪器响应，整理事件窗口。 |
| 28 | [Open3D](https://github.com/isl-org/Open3D) | 97.8 | 配准多期点云，用稳定区域的配准残差评估变形测量精度。 |
| 29 | [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | 97.7 | 提取 IFC 构件标识与属性，建立构件和监测点的对应表。 |
| 30 | [Supervision](https://github.com/roboflow/supervision) | 97.6 | 组织车辆检测结果与轨迹标注，复核遮挡后的身份切换。 |

## 31–40　样机、监测平台与科研成果

| 排名 | 项目 | 推荐分 | 建议先做的任务 |
| ---: | --- | ---: | --- |
| 31 | [KiCad](https://github.com/KiCad/kicad-source-mirror) | 97.5 | 绘制采能整流、储能和报警触发电路，检查板级连接与布线。 |
| 32 | [ESP-IDF](https://github.com/espressif/esp-idf) | 97.4 | 实现低功耗节点的休眠、唤醒和数据上报，实测单次事件耗能。 |
| 33 | [Apache IoTDB](https://github.com/apache/iotdb) | 97.3 | 以桥梁、构件和测点组织时序数据，测试持续写入和历史查询性能。 |
| 34 | [Grafana](https://github.com/grafana/grafana) | 97.2 | 将在线率、数据延迟、异常事件与检修记录放在同一时间轴上。 |
| 35 | [Node-RED](https://github.com/node-red/node-red) | 97.1 | 在测试环境串联传感器接入、格式转换与告警通知，验证断线重连。 |
| 36 | [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 97.0 | 识别扫描版规范和旧报告，重点复核小数点、负号及单位。 |
| 37 | [GROBID](https://github.com/grobidOrg/grobid) | 96.9 | 提取论文元数据和参考文献，按 DOI 去重并回查原文。 |
| 38 | [Quarto](https://github.com/quarto-dev/quarto-cli) | 96.8 | 由同一份分析代码生成带图表的科研报告，数据更新后重新渲染。 |
| 39 | [DVC](https://github.com/treeverse/dvc) | 96.7 | 关联原始数据版本、预处理参数和模型结果，保留可复算的实验记录。 |
| 40 | [Matplotlib](https://github.com/matplotlib/matplotlib) | 96.6 | 统一论文图的尺寸、字体和单位，导出矢量图并检查双栏可读性。 |

## 41–50　本地 AI、办公与数据管理

| 排名 | 项目 | 推荐分 | 建议先做的任务 |
| ---: | --- | ---: | --- |
| 41 | [MLX-LM](https://github.com/ml-explore/mlx-lm) | 96.5 | 在 Apple Silicon 上评估本地模型推理与微调，记录峰值内存和吞吐率。 |
| 42 | [llama.cpp](https://github.com/ggml-org/llama.cpp) | 96.4 | 比较不同量化等级的推理速度与答案质量，单独核对模型权重许可。 |
| 43 | [Qdrant](https://github.com/qdrant/qdrant) | 96.3 | 为规范条文和事故案例建立向量索引，保留文档版本及原文位置。 |
| 44 | [uv](https://github.com/astral-sh/uv) | 96.2 | 锁定 Python 依赖，在另一台机器上重建环境并复跑样例。 |
| 45 | [ONLYOFFICE](https://github.com/ONLYOFFICE/DesktopEditors) | 96.1 | 用含公式、题注、交叉引用和修订的论文测试 DOCX 往返兼容性。 |
| 46 | [Pandoc](https://github.com/jgm/pandoc) | 96.0 | 在 Markdown、LaTeX 和 DOCX 之间转换稿件，抽查公式与引文。 |
| 47 | [Syncthing](https://github.com/syncthing/syncthing) | 95.9 | 在获准的设备间同步研究脚本与稿件，先用测试目录验证冲突处理。 |
| 48 | [Restic](https://github.com/restic/restic) | 95.8 | 定期做独立版本备份，将随机样本恢复至空目录并核对内容。 |
| 49 | [RustDesk](https://github.com/rustdesk/rustdesk) | 95.7 | 远程连接实验工作站，查看长时间仿真进度并按需关闭会话。 |
| 50 | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | 95.6 | 按时间戳提取事故视频关键片段和图像序列，保留原视频供核对。 |

**结构抗震补充工具（不计入排名）**　[OpenSees](https://github.com/OpenSees/OpenSees) 可用于非线性时程分析和支座模拟。将代码或衍生程序用于销售产品前，请查阅[官方授权说明](https://opensees.github.io/OpenSeesDocumentation/developer/license.html)。
