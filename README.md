# Playwright UI 自动化测试框架（课程练习）

基于 **Python + Pytest + Playwright** 的 Web UI 自动化测试项目，共 57 条用例，覆盖登录、注册、项目管理、模块管理、环境管理、多账号等场景。

> 本项目基于课程提供的 Playwright + Pytest 框架练习。我完成了环境搭建、依赖与浏览器安装、用例调试与补充，最终 57 条用例全部通过。被测站点为课程练习站。

## 技术栈

- Python 3.15 / Pytest 9
- Playwright（Chromium）
- POM 分层：`pages/` 封装页面元素与操作
- pytest fixtures：多 context 隔离、登录态复用、失败自动截图/视频/trace
- Allure 报告（可选）

## 目录结构

```
playwright-ui-autotest/
├─ cases/                 # 测试用例
│  ├─ conftest.py         # 登录上下文、失败截图
│  ├─ test_login.py       # 登录
│  ├─ test_register.py    # 注册
│  ├─ test_add_project.py # 新增项目
│  ├─ test_add_module.py  # 新增模块
│  ├─ test_env_list.py    # 环境管理
│  ├─ test_project_list.py# 项目列表
│  └─ more_accounts/      # 多账号场景
├─ pages/                 # 页面对象（POM）
├─ plugins/               # pytest 插件（Playwright 封装）
├─ mocks/                 # 接口 mock 数据
├─ conftest.py            # 全局配置
├─ pytest.ini             # pytest 运行参数
├─ run.py                 # 一键执行 + 生成 Allure 报告
└─ requirements.txt
```

## 快速开始

```bash
pip install -r requirements.txt
playwright install chromium
pytest
```

常用参数：

```bash
pytest --headed                    # 打开浏览器窗口
pytest cases/test_register.py      # 只跑注册
pytest -k success                  # 只跑名字带 success 的用例
```

## 测试报告

```bash
pytest --alluredir ./reports --clean-alluredir
allure serve ./reports
```

需要先安装 Allure CLI；不装也能看 pytest 控制台结果。

## 被测站点

- 地址：`http://47.116.12.183`
- 普通账号：`py / 123456`
- 管理员：`admin / 123456`

站点为公开练习环境，可能不稳定；用例中的项目名、用户名使用随机值，避免数据冲突。

## 说明

- 57 条用例全部通过；
- `cases/more_accounts/test_x.py` 的删除场景因站点权限限制（普通账号删除返回 403，admin 看不到普通账号创建的项目），改为 admin 账号完成「创建 → 搜索 → 删除」链路，文件内有注释说明；
- 课程原始代码版权归课程作者，本仓库仅用于个人学习记录。
