# 智能研报生成器 - Code Wiki

## 1. 项目概述

**项目名称**: 智能研报生成器

**项目描述**: 基于多Agent协作的智能行业研究报告生成系统，通过自动化的任务拆解、多源数据收集、因果推理和报告生成，大幅提升行业研究效率。

**核心特性**:
- 任务拆解Agent：自动将复杂研究任务分解为结构化子任务
- 多源数据收集：支持财报、新闻、专利、政策等多源异构数据
- 因果推理引擎：构建推理树，支持正反证据论证
- 智能报告生成：自动生成Markdown/HTML格式研报

## 2. 系统架构

### 2.1 整体架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                        智能研报生成器                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  任务拆解Agent │───▶│  收集Agent群  │───▶│  推理Agent群  │       │
│  │ (Coordinator)│    │  (Collectors)│    │ (Reasoners)  │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│         │                   │                   │               │
│         │                   │                   │               │
│         ▼                   ▼                   ▼               │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │                    知识中枢 (Knowledge Hub)              │    │
│  │              - 任务状态跟踪    - 证据库                   │    │
│  │              - 推理链存储      - 来源追溯                 │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              │                                   │
│                              ▼                                   │
│                    ┌──────────────────┐                          │
│                    │   排版Agent      │                          │
│                    │ (ReportWriter)   │                          │
│                    └──────────────────┘                          │
│                              │                                   │
│                              ▼                                   │
│                    ┌──────────────────┐                          │
│                    │   最终研报输出    │                          │
│                    │   (Markdown/HTML)│                          │
│                    └──────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 数据流程

1. **输入阶段**: 用户提供研究主题和行业信息
2. **任务拆解**: Coordinator Agent将任务分解为结构化子任务
3. **数据收集**: Collector Agents从多源收集数据
4. **推理分析**: Reasoner Agents进行证据聚合和因果推理
5. **报告生成**: ReportWriter Agent生成最终研报
6. **输出阶段**: 提供Markdown/HTML格式报告下载

## 3. 核心模块职责

### 3.1 项目结构

```
research_report_generator/
├── __init__.py           # 包初始化
├── data_models.py         # 数据模型定义
├── knowledge_hub.py       # 知识中枢
├── coordinator_agent.py   # 任务拆解Agent
├── collector_agents.py    # 数据收集Agent群
├── reasoner_agents.py     # 推理分析Agent群
├── report_writer_agent.py # 报告生成Agent
└── engine.py             # 核心引擎
app.py                     # Streamlit应用
```

### 3.2 各模块详解

#### 3.2.1 [data_models.py](file:///workspace/research_report_generator/data_models.py)

**职责**: 定义项目的数据模型，包括任务状态、数据结构等。

**关键枚举/类**:
- `TaskStatus`: 任务状态枚举
  - `PENDING`: 待处理
  - `IN_PROGRESS`: 进行中
  - `COMPLETED`: 已完成
  - `FAILED`: 失败

- `Task`: 研究任务主数据模型
- `SubTask`: 子任务数据模型
- `Evidence`: 证据数据模型
- `ReasoningTree`: 推理树数据模型
- `Report`: 最终报告数据模型

#### 3.2.2 [knowledge_hub.py](file:///workspace/research_report_generator/knowledge_hub.py)

**职责**: 知识中枢，负责存储和管理任务状态、证据库、推理链等核心数据。

**主要功能**:
- 任务状态跟踪
- 证据库管理
- 推理链存储
- 来源追溯

**核心方法**:
- `create_task()`: 创建新任务
- `get_task()`: 获取任务详情
- `update_task_status()`: 更新任务状态
- `add_evidence()`: 添加证据
- `add_reasoning_chain()`: 添加推理链
- `get_all_tasks()`: 获取所有任务

#### 3.2.3 [coordinator_agent.py](file:///workspace/research_report_generator/coordinator_agent.py)

**职责**: 任务拆解Agent，将复杂研究任务分解为结构化子任务。

**输入**: 研究主题（如"新能源汽车行业2025年展望"）

**输出**: 结构化子任务列表

**拆解的典型子任务**:
1. 市场规模与增长预测
2. 竞争格局分析
3. 技术趋势研判
4. 政策环境评估
5. 投资风险分析

**核心方法**:
- `decompose_task()`: 任务拆解
- `assign_subtasks()`: 分配子任务给收集Agent

#### 3.2.4 [collector_agents.py](file:///workspace/research_report_generator/collector_agents.py)

**职责**: 数据收集Agent群，从多源异构数据中提取信息。

**Agent列表**:

| Agent | 数据源 | 输出格式 |
|-------|--------|----------|
| 财报收集Agent | 上市公司财报、招股书 | 结构化财务指标 |
| 新闻收集Agent | 财经媒体、行业报道 | 事件时间线 |
| 专利收集Agent | 专利数据库 | 技术专利地图 |
| 政策收集Agent | 监管文件、政府公告 | 政策影响评估 |

**核心方法**:
- `collect_financial()`: 收集财务数据
- `collect_news()`: 收集新闻数据
- `collect_patents()`: 收集专利数据
- `collect_policies()`: 收集政策数据
- `collect_all()`: 综合收集所有数据

#### 3.2.5 [reasoner_agents.py](file:///workspace/research_report_generator/reasoner_agents.py)

**职责**: 推理分析Agent群，对收集到的证据进行聚合和推理。

**Agent列表**:

1. **证据聚合Agent**: 整合多源证据，标注置信度
2. **因果推理Agent**: 构建推理树，追踪因果链
3. **趋势预测Agent**: 基于证据链做预测，附正反论证

**核心方法**:
- `aggregate_evidence()`: 证据聚合
- `build_reasoning_tree()`: 构建推理树
- `predict_trends()`: 趋势预测
- `reason()`: 综合推理分析

#### 3.2.6 [report_writer_agent.py](file:///workspace/research_report_generator/report_writer_agent.py)

**职责**: 报告生成Agent，将推理结果转化为结构化研报。

**功能**:
- 生成结构化研报（Markdown/HTML）
- 插入图表、引用来源
- 生成"推理树溯源图"
- 添加交互式导航目录

**核心方法**:
- `generate_report()`: 生成完整报告
- `export_markdown()`: 导出Markdown格式
- `export_html()`: 导出HTML格式

#### 3.2.7 [engine.py](file:///workspace/research_report_generator/engine.py)

**职责**: 核心引擎，协调整个流程的执行。

**核心类**: `ResearchReportEngine`

**核心方法**:
- `__init__()`: 初始化引擎
- `create_task()`: 创建研究任务
- `execute_task()`: 执行完整研究流程
- `get_hub()`: 获取知识中枢实例

## 4. 前端应用

### 4.1 [app.py](file:///workspace/app.py)

**职责**: Streamlit Web应用，提供用户交互界面。

**主要功能**:

1. **任务创建界面**
   - 研究主题输入
   - 行业选择
   - 补充描述输入

2. **任务执行区**
   - 三阶段进度显示
   - 实时状态更新

3. **报告展示区**
   - 执行摘要预览
   - 详细章节展示
   - 推理溯源展示
   - 数据统计展示

4. **下载功能**
   - Markdown格式下载
   - HTML格式下载

5. **历史任务管理**
   - 任务列表展示
   - 任务状态查看
   - 历史报告查看

**关键UI组件**:

- 侧边栏任务管理
- 主内容区状态指标
- 进度条和状态文本
- 可展开的章节展示
- 数据下载按钮

## 5. 依赖关系

### 5.1 外部依赖

见 [requirements.txt](file:///workspace/requirements.txt):

```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
```

### 5.2 技术栈

| 技术 | 用途 |
|------|------|
| Python 3.10+ | 开发语言 |
| Streamlit | Web UI框架 |
| LangGraph | 多Agent编排 |
| Neo4j | 推理图存储 |
| FAISS | 向量检索 |
| pandas | 数据处理 |
| numpy | 数值计算 |

### 5.3 模块依赖关系

```
app.py
├── research_report_generator.engine
│   ├── research_report_generator.knowledge_hub
│   ├── research_report_generator.coordinator_agent
│   ├── research_report_generator.collector_agents
│   ├── research_report_generator.reasoner_agents
│   └── research_report_generator.report_writer_agent
└── research_report_generator.data_models
```

## 6. 项目运行方式

### 6.1 环境要求

- Python 3.10+
- pip包管理器

### 6.2 安装步骤

1. **克隆项目**

```bash
git clone <repository-url>
cd /workspace
```

2. **安装依赖**

```bash
pip install -r requirements.txt
```

### 6.3 启动应用

```bash
streamlit run app.py
```

### 6.4 使用流程

1. 在浏览器中打开应用（默认地址: http://localhost:8501）
2. 在侧边栏输入研究主题（如"新能源汽车行业2025年展望"）
3. 选择行业类型
4. 点击"开始生成"
5. 等待系统完成以下三个阶段：
   - 阶段1: 数据收集
   - 阶段2: 推理分析
   - 阶段3: 报告生成
6. 查看生成的报告
7. 下载Markdown或HTML格式报告

## 7. 效率对比

| 阶段 | 传统方式 | 智能研报生成器 |
|------|---------|---------------|
| 数据收集 | 1-2天 | 30分钟 |
| 分析推理 | 1天 | 10分钟 |
| 报告撰写 | 1-2天 | 5分钟 |
| **总计** | **3-5天** | **<1小时** |

**效率提升**: 超过 **70%**

## 8. 关键设计模式

### 8.1 Agent模式

项目采用多Agent协作架构，每个Agent负责特定任务：
- 单一职责原则
- 松耦合设计
- 可扩展性强

### 8.2 知识中枢模式

使用中央知识库协调各Agent：
- 数据共享
- 状态同步
- 来源追溯

### 8.3 管道处理模式

任务执行采用管道模式：
- 阶段式处理
- 清晰的数据流
- 易于调试和扩展

## 9. 扩展性建议

### 9.1 数据源扩展

可以新增更多收集Agent：
- 社交媒体数据收集
- 行业论坛数据收集
- 竞品数据收集
- 供应链数据收集

### 9.2 推理能力扩展

可以增强推理能力：
- 时间序列预测模型
- 场景模拟
- 敏感性分析
- 风险评估模型

### 9.3 输出格式扩展

可以支持更多输出格式：
- PDF格式
- PowerPoint格式
- 交互式Dashboard
- 数据API

## 10. 许可证

MIT License

---

*本Code Wiki基于项目设计文档和现有代码生成，反映了智能研报生成器的完整架构和功能。*
