"""Research views derived from existing records and curated selections."""
import re
from radar import identity, normalized

SECTORS = dict(tunnel='TUNNELS', bridge='BRIDGES', water='WATER', drainage='DRAINAGE', gas='GAS')
MARK = '<!-- research-links -->'
# Key, task, first reproducible comparison, topic groups, curated selections
ROWS = [
('track','隧道群多源感知与盲区轨迹重构','按车辆划分测试集，分别报告跨镜身份匹配率和不同遮挡时长的位置误差。','traffic','T1-15 P13'),
('fire','隧道火灾、烟气反演与人员疏散','用独立试验核对温度和烟层高度，再比较疏散时间与可用安全时间。','fire','T16-28 G30'),
('lining','隧道衬砌病害与变化检测','对齐两期影像，按隧道留出验证，检查接缝和渗水造成的误检。','inspect','T29-36 P10'),
('modal','桥梁健康监测与运行模态识别','对同一段多通道振动分别运行 FDD 与 SSI，检查频率漂移和振型一致性。','shm data','P1 P8 P15 P19'),
('bearing','支座、车桥耦合与疲劳耐久','改变支座刚度与车辆速度，比较反力、位移和应力幅。','bridge fatigue','P2 P6 P17'),
('scour','桥梁洪水冲刷与灾害事故调查','用洪痕和水位过程校验水动力边界，再结合河床资料评估冲刷。淹没范围不能直接给出冲刷深度。','wind gis','D8-11 P14 P18 P24 P50'),
('quake','地震响应与生命线韧性','由地震动记录计算响应，对比不同损伤情景下的中断时间与服务恢复曲线。','quake','P23 P27 W1 W28'),
('supply','供水水力、漏损定位与爆管识别','先校核正常工况压力，再按独立事件统计漏报、定位距离与报警延迟。','water','W1-30'),
('flood','排水内涝、水位预测与泵站调度','按独立降雨事件检验峰值、水位到峰时间、溢流量和泵站能耗。','','D1-26'),
('sewer','排水管道病害与三维巡检','按管段划分训练与验证数据，核查缺陷类别、里程定位和重复检出。','','D27-30 P10 P28'),
('gas','燃气管网泄漏、扩散与红外监测','分别检验浓度预测、源位置误差和红外检出率，记录风场与传感器条件。','','G1-20 G30'),
('dig','第三方施工扰动与管线事故调查','按施工事件对齐视频、振动和管线位置，评估非施工振动造成的误报。','','G21-29 P5 P13 P50'),
('sensing','传感器布点、同步与稀疏状态重构','固定传感器预算，留出未参与布点的测点比较重构误差。','placement inverse','W24-27 D13 G12'),
('quality','数据质量诊断、异常预警与设备运维','回放缺测、漂移和时钟错位，按设备统计每天误报次数。','quality iot','P3 P11 P13 P33-35'),
('vision','双目位移、无人机巡检与点云测量','用已知位移或控制点核对尺度，并按距离报告误差。','vision inspect cloud bim','P10 P28-30 T34'),
('energy','压电采能与无源报警样机','由实测振动谱选择激励，比较不同负载下整流后的可用能量与触发时间。','energy cad','P2 P6 P17 P31-32'),
('simulation','多物理场建模、参数反演与不确定性','先验证网格收敛，再以独立工况检验反演参数。','fem mesh science inverse','P2 P14 P17-18'),
('ai','大模型辅助研判与事故证据检索','用脱敏历史案例检查引文能否回到原始记录，单列证据不足时的误判。','local library','P4 P12 P16 P36-37 P41-43'),
('paper','论文、专利、科研复现与工程交付','保存检索式、数据版本、环境和绘图脚本，复算图表并核对来源。','papers library write repro','P4 P6-7 P9 P20 P36-40 P44-50'),
]
FILES = dict(T='TUNNELS', W='WATER', D='DRAINAGE', G='GAS', P='TOP50')

def selected(root):
    out = {}
    for prefix, name in FILES.items():
        body = (root/(name+'.md')).read_text(encoding='utf8').split(MARK)[0]
        for n, label, url in re.findall(r'^\| (\d+) \| \[([^]]+)\]\((https://[^)]+)\)', body, re.M):
            out[prefix+str(int(n))] = (label,url)
    return out

def tags(t, field, allowed):
    values = t[field].split(',') if field in t else []
    if len(values)!=len(set(values)) or set(values)-set(allowed):
        raise ValueError('标签重复或未知 '+field+' '+t['name'])
    return values

def render(root,data):
    pool = selected(root)
    groups = {g['id']:g['name'] for g in data['groups']}
    titles = {row[0]:row[1] for row in ROWS}
    extra = {k:[] for k in SECTORS}
    direct = {k:[] for k in titles}
    for t in data['items']:
        for k in tags(t,'sectors',SECTORS):
            if any(SECTORS[k]==FILES[ref[0]] and (identity(url)==identity(t['url']) or normalized(name)==normalized(t['name'])) for ref,(name,url) in pool.items()):
                continue
            extra[k].append(t)
        for k in tags(t,'directions',titles):
            direct[k].append((t['name'],t['url']))
    lines = ['# 按研究方向找软件','', '[图谱首页](README.md) · [在线图谱](https://ethanzaiyu.github.io/zzy-urbanlifeline-atlas/) · [桥梁专项](BRIDGES.md) · [更新记录](UPDATES.md)','',
             '先按问题选择方向，再看建议的验证方法。精选入口包含软件、数据和算例，完整工具分类另列。跨方向可复用，同一方向按项目链接和名称去重。','']
    body = []
    for key,title,trial,topics,refs in ROWS:
        links, names, urls = [], set(), set()
        picks = []
        for ref in refs.split():
            lo,_,hi = ref[1:].partition('-')
            picks.extend(pool[ref[0]+str(i)] for i in range(int(lo),int(hi or lo)+1))
        for name,url in picks + direct[key]:
            if normalized(name) in names or identity(url) in urls:
                continue
            names.add(normalized(name))
            urls.add(identity(url))
            links.append(f'[{name}]({url})')
        lines.append(f'- [{title}](#{key})')
        body.extend([f'<a name="{key}"></a>',f'## {title}','',trial,'','**精选入口**　'+' · '.join(links),''])
        if topics:
            body.extend(['**完整分类**　'+' · '.join(f'[{groups[g]}](topics/{g}.md)' for g in topics.split()),''])
    (root/'RESEARCH.md').write_text('\n'.join(lines+['']+body),encoding='utf8')
    for k,filename in SECTORS.items():
        path = root/(filename+'.md')
        base = path.read_text(encoding='utf8').split(MARK)[0].rstrip()
        section = [base,'',MARK,'','[按研究方向找软件](RESEARCH.md)','']
        if extra[k]:
            section.extend(['## 持续补充',''])
            for t in extra[k]:
                section.append("- [{name}]({url}) · {use}（{license}）".format(**t))
        path.write_text('\n'.join(section).rstrip()+'\n',encoding='utf8')
