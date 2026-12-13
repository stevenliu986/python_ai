# Python 从零基础到 AI 全栈开发：学习路线

> **目标：** 从 Python 零基础出发，逐步具备开发、测试、部署 AI
> 驱动全栈应用的能力。\
> **建议周期：** 24--30 周\
> **建议投入：** 每周 10--15 小时；如果每周投入 5--7
> 小时，可将周期延长至约 9--12 个月。\
> **路线定位：** 面向已有 React、Next.js、TypeScript、Node.js、NestJS
> 经验的全栈开发者。

------------------------------------------------------------------------

## 1. 学习目标与技术路线

完成路线后，应能够：

1.  使用 Python 编写结构清晰、可维护、可测试的应用代码。
2.  使用 FastAPI 开发生产级 REST API，并连接 PostgreSQL、Redis
    等基础设施。
3.  理解机器学习、深度学习和大语言模型（LLM）的核心概念。
4.  使用主流模型 API，构建结构化输出、流式响应、工具调用等 LLM 功能。
5.  实现 Embeddings、向量检索、RAG、Agent 等常见 AI 应用模式。
6.  将 AI 后端与 Next.js
    前端集成，完成用户认证、文件上传、流式交互、数据持久化等功能。
7.  使用 Docker、CI/CD
    和云平台部署完整应用，并具备日志、监控、安全和成本控制意识。

### 推荐技术栈

  领域              推荐技术
  ----------------- -----------------------------------------------------------
  语言              Python 3、TypeScript
  Python 工程       uv、venv、pip、ruff、mypy、pytest
  Python API        FastAPI、Pydantic
  ORM / 数据库      SQLAlchemy、Alembic、PostgreSQL
  缓存 / 异步任务   Redis、Celery 或 ARQ（按项目需要）
  数据处理          NumPy、Pandas
  机器学习          scikit-learn
  深度学习          PyTorch（理解和实践基础即可）
  LLM 应用          OpenAI API 或其他模型 API、LangChain / LlamaIndex（按需）
  RAG / 向量检索    pgvector、向量数据库、Embedding 模型
  前端              Next.js、React、TypeScript
  部署              Docker、GitHub Actions、AWS

**重要原则：** 不要一开始就同时学习所有框架。先掌握 Python 原生能力和
HTTP / SQL 等基础，再逐步引入框架。LLM 应用开发初期优先直接调用模型
API，理解底层流程后再学习编排框架。

------------------------------------------------------------------------

## 2. 阶段一：Python 基础（第 1--4 周）

### 学习目标

掌握 Python
日常开发所需的语法和核心数据结构，能够独立编写小型命令行程序。

### 2.1 开发环境

学习：

-   安装和管理 Python 版本。
-   使用 VS Code 或 PyCharm。
-   Python 解释器、REPL 和脚本执行。
-   使用 `venv` 创建虚拟环境。
-   使用 `pip` 安装依赖，了解 `requirements.txt`。
-   了解 `uv`，用于更现代的 Python 项目和依赖管理。
-   理解项目目录、模块导入和包。

练习：

``` bash
python --version
python -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows 激活虚拟环境的方式与 macOS / Linux 不同，可查阅 Python
官方文档。

### 2.2 核心语法

按顺序学习：

1.  变量、基本类型、类型转换。
2.  字符串、格式化字符串、常用字符串方法。
3.  运算符、条件判断、循环。
4.  `list`、`tuple`、`set`、`dict`。
5.  切片、推导式、解包。
6.  函数、参数、默认参数、`*args`、`**kwargs`、返回值。
7.  Lambda、作用域、闭包的基本概念。
8.  异常处理：`try`、`except`、`finally`、自定义异常。
9.  文件读写、JSON、CSV。
10. 模块、包、导入机制。

重点理解 Python 的动态类型、可变与不可变对象、对象引用、浅拷贝与深拷贝。

### 2.3 面向对象编程

学习：

-   Class、Instance、属性和方法。
-   `__init__`、实例方法、类方法、静态方法。
-   继承、封装、多态、组合。
-   `__str__`、`__repr__` 等常见魔术方法。
-   `dataclass` 的用途。

不要只背语法。重点理解何时使用类、何时使用普通函数，以及如何避免过度设计。

### 2.4 第一阶段项目

**项目：命令行个人任务管理器**

功能要求：

-   新建、查看、更新、删除任务。
-   支持任务状态和优先级。
-   使用 JSON 文件持久化。
-   对非法输入进行校验。
-   将代码拆分为多个模块。
-   为核心逻辑编写基础测试。

验收标准：

-   不依赖教程逐行复制，能够独立实现。
-   能解释列表、字典、函数和类在项目中的用途。
-   能处理文件不存在、JSON 格式错误和非法输入。

------------------------------------------------------------------------

## 3. 阶段二：Python 进阶与工程实践（第 5--8 周）

### 学习目标

从"会写 Python 脚本"提升到"能编写可维护的 Python 工程代码"。

### 3.1 Python 进阶特性

学习：

-   Iterator、Iterable、Generator。
-   Decorator（装饰器）。
-   Context Manager、`with`、`__enter__`、`__exit__`。
-   `yield` 和生成器表达式。
-   类型标注：`list[str]`、`dict[str, int]`、`Optional`、`Union`。
-   `Protocol`、泛型的基本概念。
-   `dataclass`。
-   枚举、属性访问器。
-   常见标准库：`pathlib`、`datetime`、`collections`、`itertools`、`logging`。

### 3.2 异步编程

这是有 Node.js 经验的开发者值得重点学习的部分。

学习：

-   同步与异步执行的区别。
-   I/O-bound 与 CPU-bound。
-   Coroutine、`async` / `await`。
-   Event Loop。
-   `asyncio`、`asyncio.gather`。
-   异步 HTTP 请求。
-   FastAPI 异步路由的使用边界。
-   线程、进程和异步任务的区别。

重点理解：Python 的 `async` / `await` 与 JavaScript Promise
有相似之处，但事件循环、运行时和并发模型并不完全相同。CPU
密集型任务不能仅靠 `async` 自动加速。

### 3.3 工程质量

学习：

-   pytest：单元测试、参数化测试、fixture。
-   Mock 与依赖替换。
-   Ruff：Lint 和格式化。
-   mypy 或 Pyright：静态类型检查。
-   logging：结构化日志的基础。
-   环境变量和配置管理。
-   项目分层、依赖注入的基本思想。
-   Git 分支、代码审查和提交规范。

### 3.4 第二阶段项目

**项目：异步第三方 API 聚合服务**

功能要求：

-   同时请求多个公开 API。
-   使用异步 HTTP 客户端。
-   设置超时、重试和错误处理。
-   使用 Pydantic 定义数据结构。
-   记录请求日志。
-   编写 pytest 测试。
-   通过环境变量管理配置。

验收标准：

-   能解释协程、事件循环和并发 I/O。
-   能区分异常、超时和业务错误。
-   项目有清晰目录结构、类型标注和自动化测试。

------------------------------------------------------------------------

## 4. 阶段三：Python 后端开发（第 9--13 周）

### 学习目标

掌握使用 Python 构建后端服务的能力。建议以 **FastAPI**
为主，不必同时深入 Django 和 Flask。

### 4.1 FastAPI

学习：

-   路由、HTTP 方法、状态码。
-   Path、Query、Header、Cookie 参数。
-   Request / Response。
-   Pydantic 请求与响应模型。
-   数据校验和序列化。
-   依赖注入：`Depends`。
-   Middleware。
-   Exception Handler。
-   Background Tasks。
-   文件上传与下载。
-   CORS。
-   OpenAPI / Swagger 文档。
-   Streaming Response 与 SSE 的基本概念。

### 4.2 数据库与 ORM

你已经在学习 PostgreSQL，可以将其作为主要关系型数据库。

学习：

-   SQL 基础与复杂查询。
-   JOIN、聚合、子查询、CTE。
-   索引、执行计划、慢查询分析。
-   事务、隔离级别和锁。
-   SQLAlchemy 2.x。
-   ORM 与 SQL 的关系。
-   Alembic 数据库迁移。
-   连接池与事务管理。
-   数据库约束、唯一性和外键。

### 4.3 后端工程能力

学习：

-   REST API 设计。
-   Authentication 与 Authorization。
-   JWT、密码哈希、Refresh Token 的基本机制。
-   RBAC 权限模型。
-   分页、排序、过滤。
-   Redis 缓存。
-   限流和幂等性。
-   数据库连接与资源释放。
-   单元测试、集成测试。
-   Docker Compose 本地运行 API、PostgreSQL 和 Redis。

### 4.4 第三阶段项目

**项目：AI 应用的用户与文档管理后端（暂不接入 AI）**

建议目录：

``` text
backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── repositories/
│   ├── db/
│   └── main.py
├── tests/
├── alembic/
├── pyproject.toml
└── Dockerfile
```

功能要求：

-   用户注册、登录、退出。
-   JWT 认证和用户权限。
-   文档元数据 CRUD。
-   PostgreSQL 持久化。
-   Redis 缓存一个合适的查询。
-   分页、排序和过滤。
-   Alembic 数据库迁移。
-   pytest 单元测试和 API 集成测试。
-   Docker 容器化运行。

验收标准：

-   能独立设计 API 和数据库表。
-   能解释 ORM、事务、索引和连接池。
-   能处理认证、权限、校验和异常。
-   能通过 Docker 启动整套开发环境。

------------------------------------------------------------------------

## 5. 阶段四：AI、机器学习与深度学习基础（第 14--18 周）

### 学习目标

理解 AI
应用背后的基本概念，能够阅读模型相关文档，并知道何时需要机器学习、何时直接使用现成
LLM。

**注意：** 目标是成为 AI 应用工程师 / AI
全栈开发者，而不是在这个阶段就训练大型基础模型。数学和模型训练先掌握应用所需的基础即可。

### 5.1 数学与数据基础

按需学习：

-   向量、矩阵、矩阵乘法。
-   均值、方差、标准差。
-   概率与条件概率。
-   导数、梯度的直观含义。
-   余弦相似度。
-   训练集、验证集、测试集。
-   过拟合、欠拟合。

### 5.2 NumPy 与 Pandas

NumPy：

-   ndarray。
-   Shape、维度、索引和切片。
-   Broadcasting。
-   向量化运算。
-   矩阵运算。

Pandas：

-   DataFrame、Series。
-   读取 CSV / JSON。
-   缺失值和重复值处理。
-   Filter、GroupBy、Merge。
-   数据清洗与简单统计。

项目练习：读取一份公开业务数据，完成清洗、统计和可视化分析。

### 5.3 机器学习基础

使用 scikit-learn 学习：

-   监督学习与无监督学习。
-   分类与回归。
-   线性回归、逻辑回归。
-   决策树、随机森林。
-   K-Means 聚类。
-   特征工程。
-   模型训练与评估。
-   Accuracy、Precision、Recall、F1。
-   数据泄漏与交叉验证。

### 5.4 深度学习与 PyTorch 入门

学习：

-   神经网络的基本结构。
-   Tensor。
-   Forward Pass、Loss、Backpropagation。
-   Gradient Descent。
-   Optimizer。
-   Dataset、DataLoader。
-   使用预训练模型进行推理的基本方式。

PyTorch 重点在于理解
Tensor、模型输入输出、推理流程。除非职业方向明确转向模型训练 /
研究，否则不需要在初期深入复杂网络架构。

### 5.5 第四阶段项目

**项目：简单分类预测服务**

-   使用 Pandas 清洗公开数据。
-   使用 scikit-learn 训练分类模型。
-   评估模型效果。
-   保存模型文件。
-   使用 FastAPI 暴露预测 API。
-   编写测试和简单说明文档。

验收标准：

-   能解释训练、验证、测试的区别。
-   能解释过拟合和基本评估指标。
-   能将训练好的模型封装成 API。

------------------------------------------------------------------------

## 6. 阶段五：LLM 应用开发（第 19--24 周）

### 学习目标

这是 AI
全栈开发最重要的阶段。重点是掌握如何将大语言模型整合进实际业务，而不是只会编写
Prompt。

### 6.1 LLM 基础

学习：

-   Token 与 Tokenization。
-   Context Window。
-   Temperature、Top-p。
-   System / User / Assistant Messages。
-   模型输入与输出。
-   多轮对话与上下文管理。
-   模型 API 的调用方式。
-   API Key 与密钥管理。
-   Rate Limit、超时、重试。
-   Token 使用量和成本控制。
-   模型能力、延迟和成本之间的权衡。

建议先使用一个主流模型 API 完成练习，再了解其他模型供应商的兼容接口。

### 6.2 Prompt Engineering 与结构化输出

学习：

-   指令设计。
-   Few-shot Prompting。
-   结构化 JSON 输出。
-   Pydantic Schema 校验。
-   输出格式错误的处理。
-   Prompt 模板管理。
-   Prompt Injection 的基本风险。
-   模型输出不能默认视为可信数据。

项目练习：构建一个能够分析用户输入并返回结构化 JSON 的信息提取服务。

### 6.3 Embeddings 与向量检索

学习：

-   Embedding 的概念。
-   文本向量化。
-   Cosine Similarity。
-   向量相似度搜索。
-   Chunking：文档切分。
-   Metadata Filtering。
-   向量检索与传统 SQL 查询的差异。

建议先使用 PostgreSQL + pgvector，减少初期引入过多基础设施的负担。

### 6.4 RAG（Retrieval-Augmented Generation）

理解完整流程：

``` text
用户上传文档
      |
      v
文本提取 / 清洗
      |
      v
Chunking
      |
      v
Embedding
      |
      v
向量数据库（pgvector）
      |
      v
用户提出问题
      |
      v
检索相关文本片段
      |
      v
构造 Prompt + Context
      |
      v
LLM 生成回答
      |
      v
返回答案和来源引用
```

学习：

-   文档解析与文本提取。
-   Chunk Size 与 Chunk Overlap。
-   Embedding 模型选择。
-   Top-K 检索。
-   Metadata Filtering。
-   Hybrid Search 的基本概念。
-   Reranking 的作用。
-   引用来源与可追溯性。
-   RAG 评估：检索质量、答案相关性、忠实度。

不要把 RAG 简化成"向量数据库 +
LLM"。数据清洗、切分策略、检索质量和评估同样重要。

### 6.5 Tool Calling 与 Agent

学习顺序：

1.  Function / Tool Calling。
2.  将业务函数暴露为模型可调用工具。
3.  工具参数 Schema 与校验。
4.  工具执行结果回传。
5.  多工具协作。
6.  Agent 的基本循环。
7.  状态管理与执行限制。
8.  Human-in-the-loop。
9.  错误处理、超时、重试和安全边界。

先用模型 API 原生工具调用机制理解完整流程，再学习 LangChain、LangGraph
等框架。框架是提高工程效率的工具，不是理解 Agent 的前提。

### 6.6 LLM 应用评估与安全

学习：

-   固定测试集和回归测试。
-   Prompt / Model 版本管理。
-   幻觉与事实核验。
-   Prompt Injection。
-   敏感数据保护。
-   工具调用权限控制。
-   日志中避免记录不必要的个人信息。
-   模型输出的质量、延迟和成本监控。

### 6.7 第五阶段项目

**项目：AI 文档问答系统（RAG）**

功能要求：

-   上传 PDF / TXT 文档。
-   提取文本并进行 Chunking。
-   生成 Embeddings。
-   将向量和元数据保存到 pgvector。
-   用户提问时检索相关片段。
-   调用 LLM 生成回答。
-   展示答案引用的文档及片段。
-   支持多轮对话。
-   对上传、检索和生成过程记录必要日志。
-   对 RAG 结果建立一组测试问题。

验收标准：

-   能解释 RAG 的完整链路。
-   能调整 Chunk、Top-K 和检索策略。
-   能定位答案错误来自检索还是生成。
-   能保护 API Key 和用户文档数据。

------------------------------------------------------------------------

## 7. 阶段六：AI 全栈工程开发（第 25--30 周）

### 学习目标

将已有的 React / Next.js 能力与 Python、FastAPI、LLM
结合，完成可部署、可维护的 AI 产品。

### 7.1 推荐架构

``` text
                    Browser
                       |
                       v
              Next.js / React
              - UI / UX
              - Authentication
              - Chat Interface
              - File Upload
              - Streaming UI
                       |
                 HTTPS / SSE
                       |
                       v
                 FastAPI
              - REST API
              - Auth / RBAC
              - LLM Service
              - RAG Pipeline
              - Tool Calling
                       |
          +------------+-------------+
          |            |             |
          v            v             v
      PostgreSQL     Redis       LLM API
      + pgvector     Cache       Provider
          |
          v
      File Storage
      (S3-compatible)
```

职责划分建议：

-   **Next.js：** 页面、交互、登录体验、文件上传界面、聊天界面。
-   **FastAPI：** AI 业务逻辑、RAG、模型调用、工具执行和数据访问。
-   **PostgreSQL：** 用户、会话、消息、文档元数据和业务数据。
-   **pgvector：** Embeddings 和向量检索。
-   **Redis：** 缓存、限流或任务状态（按实际需求）。
-   **Object Storage：**
    保存原始文件，不建议将大文件直接存入普通业务表。
-   **LLM Provider：** 提供模型推理能力。

不必强制把所有业务都迁移到 Python。已有 Node.js / NestJS
服务可以继续承担适合它的业务职责，Python 服务专注 AI
能力。根据团队和系统复杂度选择模块化单体或独立服务，避免为了技术栈而过度拆分微服务。

### 7.2 前端需要补充的知识

你已经具备 React / Next.js 基础，重点补充：

-   AI SDK 或模型供应商提供的前端集成方案。
-   SSE / Streaming UI。
-   Token 逐步输出与中断生成。
-   Chat History。
-   乐观更新与错误恢复。
-   文件上传进度。
-   Markdown / Code Block 渲染。
-   引用来源展示。
-   长任务状态和重新连接。
-   前端对模型输出的安全渲染。

### 7.3 后端需要补充的知识

-   SSE 与 WebSocket 的适用场景。
-   异步模型调用。
-   后台任务与任务队列。
-   文件解析与异步处理。
-   多用户数据隔离。
-   Rate Limiting。
-   幂等性。
-   模型供应商抽象。
-   超时、重试和降级。
-   日志、Tracing 和指标监控。
-   数据库迁移与备份。

### 7.4 部署与生产工程

学习：

-   Dockerfile、Docker Compose。
-   容器化 Next.js 和 FastAPI。
-   环境变量和 Secret 管理。
-   GitHub Actions CI/CD。
-   AWS 基础服务：S3、ECS、CloudFront、IAM、CloudWatch。
-   HTTPS、域名和反向代理。
-   数据库备份和迁移。
-   结构化日志、错误追踪和健康检查。
-   LLM Token 成本、延迟和错误率监控。

### 7.5 最终毕业项目：AI Knowledge Assistant

建议把前面几个阶段的成果整合为一个完整产品。

**核心功能**

1.  用户注册、登录和权限管理。
2.  创建多个知识库。
3.  上传 PDF、TXT、Markdown 文档。
4.  后台解析文档、切分并生成 Embeddings。
5.  使用 pgvector 进行检索。
6.  基于 RAG 回答用户问题。
7.  展示引用来源和相关文档片段。
8.  支持多轮聊天和历史记录。
9.  支持流式输出和停止生成。
10. 支持基础的管理和使用量统计。

**工程要求**

-   前后端职责清晰。
-   数据库结构合理，具备必要索引和约束。
-   用户只能访问授权的知识库和文档。
-   API Key 存放在服务端。
-   上传文件进行类型、大小和安全校验。
-   对模型调用设置超时、限流和成本保护。
-   有单元测试、集成测试和关键 RAG 回归测试。
-   使用 Docker 部署。
-   通过 CI/CD 自动运行测试和构建。
-   有日志、错误处理和部署文档。

**毕业验收标准**

-   能从空项目独立搭建前后端。
-   能解释一次提问从前端到检索再到模型响应的完整链路。
-   能定位 API、数据库、检索和模型调用的问题。
-   能在部署环境中运行，并处理常见故障。
-   能说明系统的安全边界、成本和性能瓶颈。

------------------------------------------------------------------------

## 8. 每周学习节奏

建议每周投入 10--15 小时：

  活动                 每周时间 说明
  ----------------- ----------- ------------------------------
  学习文档 / 教程     3--4 小时 理解概念，不追求看完所有内容
  编码练习            3--4 小时 每个知识点都写代码
  项目开发            3--5 小时 将知识点整合到真实项目
  复盘                1--2 小时 整理问题、测试和技术笔记

每周至少完成一个可运行的成果。不要将"看完课程"当作完成标准。

### 每个知识点的学习闭环

1.  阅读官方文档或高质量教程。
2.  用最小代码示例验证概念。
3.  不看教程独立重写。
4.  在项目中使用该知识点。
5.  编写测试，验证边界情况。
6.  记录常见错误和自己的理解。

------------------------------------------------------------------------

## 9. 推荐学习资源

优先使用官方文档，遇到具体问题再补充课程和文章。

### Python

-   Python 官方教程：https://docs.python.org/3/tutorial/
-   Python 官方文档：https://docs.python.org/3/
-   Real Python：https://realpython.com/

### Python 工程与 FastAPI

-   FastAPI：https://fastapi.tiangolo.com/
-   Pydantic：https://docs.pydantic.dev/
-   SQLAlchemy：https://docs.sqlalchemy.org/
-   Alembic：https://alembic.sqlalchemy.org/
-   pytest：https://docs.pytest.org/
-   uv：https://docs.astral.sh/uv/

### 数据与机器学习

-   NumPy：https://numpy.org/doc/
-   Pandas：https://pandas.pydata.org/docs/
-   scikit-learn：https://scikit-learn.org/stable/user_guide.html
-   PyTorch：https://pytorch.org/tutorials/

### LLM 与 AI 应用

-   Hugging Face：https://huggingface.co/learn
-   OpenAI API 文档：https://platform.openai.com/docs/
-   LangChain：https://docs.langchain.com/
-   LangGraph：https://docs.langchain.com/oss/python/langgraph/overview
-   LlamaIndex：https://docs.llamaindex.ai/
-   pgvector：https://github.com/pgvector/pgvector

### 前端与部署

-   Next.js：https://nextjs.org/docs
-   React：https://react.dev/learn
-   Docker：https://docs.docker.com/
-   AWS 文档：https://docs.aws.amazon.com/

**文档会持续更新。** 学习时应以当前官方文档中的版本和 API
为准，不要只依赖旧教程。

------------------------------------------------------------------------

## 10. 作品集规划

建议最终至少有三个可以展示的项目：

  项目                            展示能力
  ------------------------------- --------------------------------------------
  Python 异步 API 服务            Python 语法、异步编程、工程结构、测试
  FastAPI + PostgreSQL 业务 API   后端设计、数据库、认证、Docker
  AI Knowledge Assistant          LLM、RAG、向量检索、Next.js、FastAPI、部署

每个项目的 README 至少包含：

-   项目背景和解决的问题。
-   技术栈和架构图。
-   本地启动步骤。
-   环境变量说明（不要提交真实密钥）。
-   API / 数据库设计。
-   测试和部署方式。
-   已知限制与后续改进。

对于求职展示，第三个项目应重点说明你如何处理检索质量、模型成本、权限隔离、失败恢复和生产环境可观测性，而不只是展示聊天
UI。

------------------------------------------------------------------------

## 11. 学习优先级与常见误区

### 必须优先掌握

-   Python 基础和类型标注。
-   Python 异步编程。
-   FastAPI、Pydantic。
-   PostgreSQL、SQLAlchemy、数据库索引。
-   pytest 和工程化。
-   LLM API、结构化输出、Tool Calling。
-   Embeddings、RAG、向量检索。
-   Next.js 与 FastAPI 的集成。
-   Docker、部署、安全和监控。

### 暂时不必深入

-   Django 与 Flask 的全部生态。
-   高级数学证明。
-   从零训练大型语言模型。
-   CUDA / GPU 底层优化。
-   同时学习多个 Agent 框架。
-   复杂的多 Agent 系统。
-   Kubernetes 和复杂微服务架构（在实际项目需要之前）。

### 常见误区

1.  **只学语法，不做项目：** Python 语法只是起点，必须通过 API
    和完整应用建立工程能力。
2.  **过早学习大量 AI 框架：** 先直接调用模型
    API，理解请求、响应、工具调用和 RAG 的基本流程。
3.  **把 RAG 当作简单的向量搜索：**
    文档处理、切分、检索、重排、评估都影响最终效果。
4.  **忽略传统后端能力：** AI
    产品仍然需要认证、授权、事务、缓存、限流和安全。
5.  **忽略模型成本：** 必须关注 Token 用量、模型选择、缓存、超时和重试。
6.  **为了使用 Python 重写所有 Node.js 服务：**
    应按业务边界选择技术，不要为了技术统一而增加迁移成本。

------------------------------------------------------------------------

## 12. 最终学习检查清单

### Python 基础与工程

-   [ ] 能独立编写 Python 模块和包
-   [ ] 理解可变对象、引用、异常和 OOP
-   [ ] 会使用类型标注和 Pydantic
-   [ ] 理解 Iterator、Generator 和 Decorator
-   [ ] 能使用 asyncio 编写异步 I/O
-   [ ] 会使用 pytest、Ruff 和日志

### 后端开发

-   [ ] 能使用 FastAPI 设计 REST API
-   [ ] 能使用 SQLAlchemy 和 Alembic
-   [ ] 熟悉 PostgreSQL 事务、索引和查询优化
-   [ ] 能实现认证、授权和数据隔离
-   [ ] 能使用 Redis 和 Docker Compose

### AI 应用开发

-   [ ] 能调用 LLM API
-   [ ] 能实现结构化输出
-   [ ] 理解 Token、Context Window 和 Embeddings
-   [ ] 能实现文档 Chunking 和向量检索
-   [ ] 能构建并评估 RAG
-   [ ] 能实现 Tool Calling
-   [ ] 理解 Agent 的执行循环和安全边界
-   [ ] 能评估答案质量、延迟和成本

### AI 全栈与生产部署

-   [ ] 能使用 Next.js 构建 AI 聊天界面
-   [ ] 能实现 SSE 流式响应
-   [ ] 能将 Next.js 与 FastAPI 集成
-   [ ] 能实现文件上传、知识库和聊天历史
-   [ ] 能使用 Docker 部署完整应用
-   [ ] 能配置 CI/CD 和云端运行环境
-   [ ] 能处理日志、监控、安全和成本控制

------------------------------------------------------------------------

## 13. 给已有全栈开发经验者的学习建议

你不需要把自己当作完全没有开发经验的初学者。

已有的 React、Next.js、TypeScript、Node.js、NestJS
经验，可以直接迁移到以下领域：

  已有经验                       可迁移到 AI 全栈开发的能力
  ------------------------------ -----------------------------
  TypeScript 类型系统            Python Type Hints、Pydantic
  NestJS Dependency Injection    FastAPI Depends、服务分层
  Node.js Async / Await          Python asyncio
  Prisma / TypeORM               SQLAlchemy、Alembic
  REST / GraphQL API             FastAPI API 设计
  Jest / Playwright              pytest、API 集成测试
  Next.js SSR / Server Actions   AI 前端与后端集成
  AWS / Docker / CI/CD           AI 应用部署和运维

因此，建议将更多时间放在 Python 的语言差异、数据处理、LLM、RAG 和 AI
产品工程上，而不是重复学习已经熟悉的 Web 开发概念。

**最重要的学习策略：每完成一个阶段，就留下一个可以运行、测试和展示的项目。**
这样最终得到的不只是 Python 知识，而是一套能够用于实际工作和求职的 AI
全栈工程能力。
