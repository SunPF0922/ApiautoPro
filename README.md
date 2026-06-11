# 接口自动化测试框架（pytest + allure）

一个分层设计的接口自动化测试框架,基于 `pytest` + `requests` + `allure`，演示企业级接口测试的标准实践：**分层架构、数据驱动、接口关联、可视化报告**。

> 实践项目，接口以 [httpbin.org](https://httpbin.org) 为被测对象，业务命名对应实际工作中的 BOM 管理等模块。

## ✨ 特性

- **五层分层架构**：配置 / 工具 / 接口 / 数据 / 用例彻底解耦，改动只影响一层
- **数据驱动**：一套测试逻辑 + 多组数据自动展开成多条用例（`@pytest.mark.parametrize`）
- **接口关联**：登录动态拿 token → 自动传递给后续接口，token 不写死
- **allure 报告**：通过率、失败堆栈、每步请求/响应详情、按模块与优先级分类

## 📁 项目结构

```
api_framework/
├── config/          # 配置层:域名、超时等环境信息(换环境只改这里)
│   └── config.py
├── utils/           # 工具层:通用发请求引擎(拼地址/带token/超时/日志/allure记录)
│   └── api_client.py
├── api/             # 接口层:每个接口封装成一个方法(URL变了只改这层)
│   └── httpbin_api.py
├── data/            # 数据层:测试数据,数据驱动的数据源
│   └── bom_data.py
├── testcases/       # 用例层:只写测试逻辑 + 断言
│   ├── test_bom.py        # BOM 增删改查
│   ├── test_relation.py   # 登录鉴权 + 接口关联
│   └── test_common.py     # 系统通用接口
├── conftest.py      # fixture:登录关联、装配各层
├── pytest.ini       # pytest 配置
└── requirements.txt
```

### 分层职责一句话

| 层 | 管什么 | 什么时候改 |
|----|--------|-----------|
| config | 环境信息(域名/超时/账号) | 换测试/预发/生产环境 |
| utils | 怎么发一个 HTTP 请求(与业务无关) | 几乎不变 |
| api | 每个业务接口的 URL/方法/参数 | 接口定义变了 |
| data | 测试数据 | 加场景、改数据 |
| testcases | 测试逻辑 + 断言 | 加用例 |

## 🚀 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行全部用例(结果写入 allure-results/)
pytest

# 3. 生成并打开 allure 报告(需先安装 allure 命令行工具)
allure generate allure-results -o allure-report --clean
allure open allure-report
```

> allure 命令行工具需单独安装（依赖 Java）：见 [allure 官方文档](https://allurereport.org/docs/install/)。

## 🔑 核心设计说明

- **数据驱动**：测试数据集中在 `data/` 层，加测试场景只需加数据，用例代码不动。
- **接口关联**：`conftest.py` 的登录 fixture 先调登录接口拿动态 token，设进 session，后续请求自动携带 —— 模拟真实 token 处理流程。
- **两层断言**：每条用例同时校验 HTTP 状态码（接口通没通）和业务字段（数据对不对）。

## 📊 测试覆盖

覆盖 11 个接口、17 条用例，包含 BOM 增删改查、登录鉴权、接口关联、状态码校验等场景，含数据驱动多组数据。
