# 张艺璇｜实习求职作品集

面向岗位：**软件测试实习生 / 测试助理**、**IT 实施工程师实习生 / 技术支持**、**数据分析助理 / 数据运营**

![作品集页面预览](assets/preview.png)

本仓库用于展示岗位相关的基础能力、项目复盘和脱敏作品。内容按“原始项目复盘、可复用模板、合成数据演示”三类标注，不包含客户名称、内网地址、账号、密钥、设备序列号或原项目中的受限制代码。

## 作品导航

| 作品 | 展示能力 | 适合岗位 | 入口 |
|---|---|---|---|
| 物联网网关联调与验证 | OpenWrt、腾讯云 IoT、MQTT、串口通信、设备认证、跨端联调 | 软件测试、IT 实施/技术支持 | [查看项目](projects/iot-gateway/README.md) |
| 移动端自动化与数据评估 | Python、MonkeyRunner、UIAutomator、异常处理、特征处理、指标对比 | 软件测试、数据分析助理 | [查看项目](projects/automation-data/README.md) |
| 等保测评资产核验复盘 | IT 资产盘点、字段核对、电子化录入、分类归档、问题记录 | IT 实施/技术支持、测试助理 | [查看复盘](docs/it-support/README.md) |
| 测试设计样例 | 测试用例、缺陷报告、测试总结模板 | 软件测试 | [查看资料](docs/software-testing/README.md) |

## 岗位能力对应

### 软件测试

- 能将设备接入、状态展示、控制命令和串口模拟拆成可验证的测试点。
- 使用 Python 编写移动端自动化流程，处理控件 ID 变化、网络延迟等异常。
- 能按“前置条件—操作步骤—预期结果—实际结果”记录问题。
- 了解功能测试、测试用例、缺陷生命周期和回归检查的基本流程。

相关材料：[测试用例样例](docs/software-testing/test-cases.csv)、[缺陷报告模板](docs/software-testing/bug-report-template.md)、[测试总结模板](docs/software-testing/test-summary-template.md)

### IT 实施 / 技术支持

- 参与过等保测评项目，按字段核对服务器、交换机等 IT 资产信息并参与维护台账。
- 能按规范完成系统配置、账号及基础信息的采集、录入和归档。
- 具备 Linux、TCP/IP、路由交换、Wireshark、OpenWrt、MQTT 和串口通信基础。
- 熟悉项目资料检查、问题记录和现场协作流程。

相关材料：[IT 支持复盘](docs/it-support/README.md)、[资产台账模板](docs/it-support/asset-ledger-template.csv)、[问题记录模板](docs/it-support/issue-log-template.csv)、[基础排障手册](docs/it-support/troubleshooting-runbook.md)

### 数据分析助理

- 使用 Python 完成移动端自动化数据采集，处理动态页面和网络异常。
- 对包长序列进行特征处理，使用准确率、Macro-F1、精确率和召回率比较模型。
- 使用 matplotlib 展示多模型评估结果，能将“数据—指标—结论”组织成实验记录。
- 在项目资料与资产信息处理工作中重视口径一致、信息准确和结果可追溯。

相关材料：[自动化与数据评估](projects/automation-data/README.md)、[指标计算演示](projects/automation-data/scripts/metrics_demo.py)、[指标图](projects/automation-data/docs/metrics-comparison.svg)

## 材料真实性说明

- **项目复盘**：根据本人参与的项目功能、职责和技术点整理。原项目依赖硬件、APP、云账号或团队代码的部分不能直接运行，因此仓库提供架构、验证清单、测试设计和面试复盘。
- **脱敏模板**：资产、问题记录和归档清单均使用虚构字段值，不包含实习单位客户数据。
- **合成数据演示**：`projects/automation-data/data/synthetic_predictions.csv` 为人工构造的教学演示数据，不代表原项目真实实验结果。

## 联系方式

邮箱：2389369862@qq.com

完整简历可在招聘沟通中单独提供。公开仓库不放置手机号、出生年月和证件照。
