# testcases/test_relation.py
# ============================================================
# 【用例层 · 登录鉴权 + 接口关联】★Day9 改动★ 加 allure 装饰器。
#   conftest 里的关联藏在 fixture 里(真实项目就该这么用,用例无感)。
#   这个文件特意把"取值 → 传值 → 验证传递成功"写在用例里,让关联逻辑看得见。
# ============================================================

import allure
from api.httpbin_api import HttpbinApi


@allure.feature("登录鉴权")
class TestAuth:

    @allure.story("接口关联")
    @allure.severity(allure.severity_level.BLOCKER)    # P0:登录挂了全盘皆输
    @allure.title("登录拿token并正确传给下个接口")
    def test_token_relation(self, client):
        """接口关联完整演示:登录接口拿 token → 传给业务接口 → 断言 token 正确传递。"""
        api = HttpbinApi(client)

        with allure.step("调登录接口,取出 token(关联的取值)"):
            token = api.login().json()["uuid"]
            assert token, "登录应返回非空 token"

        with allure.step("把 token 设进引擎(关联的传值)"):
            client.set_token(token)

        with allure.step("调业务接口,验证 token 被正确传递"):
            bearer_resp = api.get_bearer()
            assert bearer_resp.status_code == 200
            assert bearer_resp.json()["authenticated"] is True
            assert bearer_resp.json()["token"] == token   # 取的值==传到的值

    @allure.story("鉴权校验")
    @allure.severity(allure.severity_level.CRITICAL)   # P0
    @allure.title("带token访问鉴权接口应通过")
    def test_bearer_with_token(self, api):
        """token 由 conftest 登录 fixture 动态拿到,自动带上。"""
        r = api.get_bearer()
        assert r.status_code == 200
        assert r.json()["authenticated"] is True
