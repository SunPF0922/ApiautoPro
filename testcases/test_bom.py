# testcases/test_bom.py
# ============================================================
# 【用例层 · BOM 管理】★Day9 改动★ 加 allure 装饰器,让报告能分类、有标题、带优先级。
#   @allure.feature  → 大模块(报告里按它分组,对应"BOM管理")
#   @allure.story    → 子功能(新增/查询/更新/删除)
#   @allure.title    → 用例标题(报告里显示中文,比函数名好看)
#   @allure.severity → 优先级,对应你平时的 P0/P1/P2:
#                      BLOCKER/CRITICAL≈P0,NORMAL≈P1,MINOR/TRIVIAL≈P2
# ============================================================

import allure
import pytest
from data.bom_data import BOM_CASES


@allure.feature("BOM管理")
class TestBom:
    """BOM 模块的接口测试。用 class 把同模块用例归到一起。"""

    # ---------- 新增(数据驱动) ----------
    @allure.story("新增BOM")
    @allure.severity(allure.severity_level.CRITICAL)   # P0
    @pytest.mark.parametrize(
        "desc, payload, exp_code, exp_qty", BOM_CASES,
        ids=[c[0] for c in BOM_CASES],
    )
    def test_post_bom(self, api, desc, payload, exp_code, exp_qty):
        allure.dynamic.title(f"新增BOM-{desc}")        # 动态标题,带上数据描述
        r = api.post_bom(payload)
        assert r.status_code == 200
        body = r.json()
        assert body["json"]["物料编码"] == exp_code
        assert body["json"]["数量"] == exp_qty

    # ---------- 查询 ----------
    @allure.story("查询BOM")
    @allure.severity(allure.severity_level.NORMAL)     # P1
    @allure.title("按物料编码查询BOM")
    def test_query_bom(self, api):
        r = api.query_bom({"物料编码": "WL001"})
        assert r.status_code == 200
        # httpbin 的 /get 把查询参数原样回显在 args 里
        assert r.json()["args"]["物料编码"] == "WL001"

    # ---------- 全量更新 ----------
    @allure.story("更新BOM")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("全量更新BOM数量")
    def test_update_bom(self, api):
        r = api.update_bom({"物料编码": "WL001", "数量": 200})
        assert r.status_code == 200
        assert r.json()["json"]["数量"] == 200

    # ---------- 局部更新 ----------
    @allure.story("更新BOM")
    @allure.severity(allure.severity_level.MINOR)      # P2
    @allure.title("局部更新BOM单价")
    def test_patch_bom(self, api):
        r = api.patch_bom({"单价": 9.9})
        assert r.status_code == 200
        assert r.json()["json"]["单价"] == 9.9

    # ---------- 删除 ----------
    @allure.story("删除BOM")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("按ID删除BOM")
    def test_delete_bom(self, api):
        r = api.delete_bom({"id": "WL001"})
        assert r.status_code == 200
        assert r.json()["args"]["id"] == "WL001"
