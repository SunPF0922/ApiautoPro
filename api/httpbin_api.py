# api/httpbin_api.py
# ============================================================
# 【接口层】每个接口封装成一个方法。用例不直接拼 URL,只调这里的方法。
#   ★Day9 改动★ 从 3 个接口扩到 11 个,覆盖 增/删/改/查/鉴权 等场景,
#   让 allure 报告有足够内容(10+ 接口)。每个方法标了对应模云的哪类业务。
# ============================================================


class HttpbinApi:
    """把 httpbin 的接口封装成方法(对应模云里 BomApi、ProcessApi 这类)。"""

    def __init__(self, client):
        self.client = client

    # ---------- 鉴权 / 登录 ----------
    def login(self):
        """① 登录接口:服务端动态下发唯一 token(用 /uuid 模拟)。"""
        return self.client.get("/uuid")

    def get_bearer(self):
        """② 鉴权查询接口:校验 token,回显已登录状态(对应模云:查需登录态的数据)。"""
        return self.client.get("/bearer")

    # ---------- BOM 增删改查(对应模云 BOM 管理) ----------
    def post_bom(self, payload):
        """③ 新增 BOM(对应 POST /api/bom/add)。"""
        return self.client.post("/post", json=payload)

    def query_bom(self, params):
        """④ 按条件查询 BOM(对应 GET /api/bom/list?物料编码=xxx)。"""
        return self.client.get("/get", params=params)

    def update_bom(self, payload):
        """⑤ 全量更新 BOM(对应 PUT /api/bom/update)。"""
        return self.client.put("/put", json=payload)

    def patch_bom(self, payload):
        """⑥ 局部更新 BOM,只改部分字段(对应 PATCH /api/bom)。"""
        return self.client.patch("/patch", json=payload)

    def delete_bom(self, params):
        """⑦ 删除 BOM(对应 DELETE /api/bom/delete?id=xxx)。"""
        return self.client.delete("/delete", params=params)

    # ---------- 通用 / 系统类 ----------
    def get_status(self, code):
        """⑧ 指定状态码接口:测试不同 HTTP 状态码处理(对应异常码校验)。"""
        return self.client.get(f"/status/{code}")

    def get_headers(self):
        """⑨ 查询请求头接口:验证请求头是否正确携带。"""
        return self.client.get("/headers")

    def get_ip(self):
        """⑩ 查询来源 IP 接口(对应系统:获取客户端信息)。"""
        return self.client.get("/ip")

    def get_json(self):
        """⑪ 获取 JSON 数据接口(对应:查询返回结构化数据)。"""
        return self.client.get("/json")
