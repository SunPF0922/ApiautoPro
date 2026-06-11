# utils/api_client.py
# ============================================================
# 【工具层】通用发请求引擎,跟具体业务无关。
#   ★Day9 改动★ ① 补齐 put/patch/delete 方法(配合扩展的接口);
#               ② 接入 allure:每次请求自动生成一个报告步骤,并把
#                  "请求参数 / 响应内容"作为附件挂到报告里 —— 失败时一眼看清发了啥、回了啥。
#   记忆点:这一层仍然不认识"BOM",它只认识"怎么发一个 HTTP 请求 + 怎么记录到报告"。
# ============================================================

import requests
import allure          # ★Day9 新增★ 报告插件


class ApiClient:
    """统一发请求的工具类:统一域名、超时、token、日志、allure 记录。"""

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()   # 会话保持:token 设一次后续自动带

    def set_token(self, token):
        """登录拿到 token 后调一次,之后所有请求自动带 Authorization。"""
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def request(self, method, path, **kwargs):
        """所有请求的总入口:拼地址 + 发请求 + 打日志 + 记录到 allure。"""
        url = self.base_url + path
        kwargs.setdefault("timeout", self.timeout)

        # ★用 allure.step 把这次请求包成报告里的一个"步骤",标题就是 方法+地址
        with allure.step(f"{method.upper()} {url}"):
            print(f"\n>>> 发请求 {method} {url}  参数={kwargs}")
            # 把请求参数作为附件挂到报告(失败时能看清发了什么)
            allure.attach(str(kwargs), "请求参数", allure.attachment_type.TEXT)

            resp = self.session.request(method, url, **kwargs)

            print(f"<<< 收响应 状态码={resp.status_code}  内容={resp.text[:120]}")
            # 把响应状态码 + 正文作为附件挂到报告
            allure.attach(
                f"状态码: {resp.status_code}\n\n{resp.text}",
                "响应内容", allure.attachment_type.TEXT,
            )
        return resp

    # ---------- 各 HTTP 方法的快捷入口 ----------
    def get(self, path, **kwargs):
        return self.request("get", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("post", path, **kwargs)

    def put(self, path, **kwargs):
        return self.request("put", path, **kwargs)

    def patch(self, path, **kwargs):
        return self.request("patch", path, **kwargs)

    def delete(self, path, **kwargs):
        return self.request("delete", path, **kwargs)
