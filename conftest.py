# conftest.py(放在框架根目录)
# ============================================================
# 作用①:放在根目录的 conftest.py 会让 pytest 把本目录加入导入路径,
#         这样下面的 from utils.. / from api.. / from config.. 才找得到。
# 作用②:提供 fixture —— 把“配好域名+登录好token的接口对象”准备好,
#         用例直接拿来用,不用每条都重复创建。
# 它是“总装车间”:把 config(零件)、utils(引擎)、api(接口)组装成成品交给用例。
# ============================================================

import pytest
from utils.api_client import ApiClient    # 工具层:发请求引擎
from api.httpbin_api import HttpbinApi     # 接口层:接口方法
from config import config                  # 配置层:域名/超时/token


@pytest.fixture
def client():
    """★Day8 新增★ 一个"还没登录"的原始发请求引擎(不带 token)。
    用途:给 test_relation.py 做"手动接口关联"演示,让取值/传值过程看得见。
    """
    return ApiClient(base_url=config.BASE_URL, timeout=config.TIMEOUT)


@pytest.fixture
def api():
    """准备一个【真正登录好】的接口对象,交给用例使用。
    ★Day8 改动★ 不再用 config 里写死的 token,而是走真实的接口关联流程:
        先调登录接口拿动态 token → 设进引擎 → 后续用例自动带这个 token。
    这就是真实框架里 token 的标准处理方式(登录在 setup 阶段做好,用例无感)。
    """
    # ① 造发请求引擎
    client = ApiClient(base_url=config.BASE_URL, timeout=config.TIMEOUT)
    api = HttpbinApi(client)
    # ② 调登录接口,从响应里【取值】拿到 token —— 接口关联第一步
    token = api.login().json()["uuid"]
    # ③ 把 token【传】进引擎,后续所有请求自动带上 —— 接口关联第二步
    client.set_token(token)
    # ④ 返回这个"已登录"的接口对象
    return api
