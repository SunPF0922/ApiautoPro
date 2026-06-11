# testcases/test_common.py
# ============================================================
# 【用例层 · 系统/通用接口】★Day9 新增★ 覆盖状态码、请求头、IP、JSON 等通用接口,
#   让接口总数达到 10+,报告内容更丰富。
# ============================================================

import allure
import pytest


@allure.feature("系统接口")
class TestCommon:

    @allure.story("状态码校验")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("code", [200, 201, 400, 404, 500])  # 数据驱动:一次测5个状态码
    def test_status_code(self, api, code):
        allure.dynamic.title(f"接口返回状态码-{code}")
        r = api.get_status(code)
        assert r.status_code == code      # 断言服务端真的返回了我们要的状态码

    @allure.story("请求头校验")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("请求头携带Authorization")
    def test_headers_has_token(self, api):
        r = api.get_headers()
        assert r.status_code == 200
        # 登录后 Header 里应带上 Authorization
        assert "Authorization" in r.json()["headers"]

    @allure.story("系统信息")
    @allure.severity(allure.severity_level.TRIVIAL)
    @allure.title("查询来源IP")
    def test_get_ip(self, api):
        r = api.get_ip()
        assert r.status_code == 200
        assert "origin" in r.json()        # httpbin 用 origin 字段返回来源 IP

    @allure.story("系统信息")
    @allure.severity(allure.severity_level.TRIVIAL)
    @allure.title("获取JSON结构化数据")
    def test_get_json(self, api):
        r = api.get_json()
        assert r.status_code == 200
        assert "slideshow" in r.json()     # httpbin 的 /json 固定返回 slideshow 结构
