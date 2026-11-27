# 小红书查询 HTTP 服务

本仓库基于 Spider_XHS 二次开发，用于言房的小红书采集。言房的 HTTP 入口、接口定义和业务实现位于 `spider_api/`，路由按笔记、用户、评论和账号拆分。上游命令行入口为 `main.py`。

## 启动

在仓库根目录执行。小红书客户端需要 Node.js 读取项目中的签名脚本。

```bash
python -m pip install -r requirements.txt
npm install
python -m spider_api.app
```

服务监听 `0.0.0.0:5000`。Docker 从仓库根目录构建，容器通过同一个模块启动。

## 接口

接口接收 POST JSON，在请求体的 `cookie` 字段传入完整的小红书登录 Cookie。

| 接口 | 用途 |
| --- | --- |
| `/api/note/info` | 笔记详情 |
| `/api/note/search` | 笔记搜索 |
| `/api/user/notes` | 作者全部笔记 |
| `/api/user/notes/page` | 作者笔记分页 |
| `/api/note/comments/page` | 一级评论分页 |
| `/api/note/comments/top` | 全部一级评论 |
| `/api/note/comments/all` | 全部评论，含子评论 |
| `/api/checkLogin` | 校验 Cookie 登录状态 |

笔记和评论的参数及返回示例见 [接口示例](docs/api_examples.md)。

### Cookie 校验

`POST /api/checkLogin` 接收 `{"cookie":"REPLACE_WITH_FULL_COOKIE"}`。查询完成时返回
`{"code":0,"msg":"success","data":{"loggedIn":true}}`。平台明确返回访客或未登录时，
`data.loggedIn` 为 `false`。超时或无法确认状态时返回 `code: -1` 和 `data: null`。
