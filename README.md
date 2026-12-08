# Spider King

<img width="1024" height="572" alt="Spider King" src="https://github.com/user-attachments/assets/a621e863-09c6-418f-a320-d453f3330f7a" />

面向 Web 协议逆向的 AI 编程助手 Skill，帮助你从页面、抓包或脚本中找到真实请求，恢复动态参数与会话状态，构建可独立运行的 Python 采集器。

## 能做什么

- **请求追踪**：定位真实接口、调用链和发包前的参数改写。
- **参数还原**：分析签名、Token、动态 Cookie，以及 JS / WASM 中的关键逻辑。
- **会话恢复**：梳理 bootstrap、挑战流程、状态绑定与刷新机制。
- **协议解析**：处理 WebSocket、GraphQL、protobuf 和响应解码链。
- **离线分析**：利用 HAR、请求响应、JS 文件或固定样本，做代码还原与差分验证。
- **采集器交付**：由 Python 负责请求、解析与采集，必要时配合小型本地 JS / WASM helper。

适用于网页与 Web API 的协议恢复。APK、原生 App 和小程序逆向需使用对应工具。

## 工作方式

1. 根据目标和已有样本选择分析路径；离线材料足够时，直接从样本开始。
2. 通过网络与代码证据，确认真实请求、动态状态的来源和写入位置。
3. 在本地恢复必要逻辑，用固定样本、正反对照和业务结果验证。
4. 按任务交付分析证据、可调用 helper、单次重放脚本或完整采集器。

浏览器用于观察和调试。最终重放与采集通过本地协议代码运行，无需人工点击或浏览器自动化。

## 安装

将仓库放入 Codex 的技能目录：

```bash
git clone https://github.com/aoyunyang/spider-king-skill.git ~/.codex/skills/spider-king
```

Windows PowerShell：

```powershell
git clone https://github.com/aoyunyang/spider-king-skill.git "$env:USERPROFILE\.codex\skills\spider-king"
```

Python 用于协议重放与采集；部分任务需要 Node.js 或本地 WASM helper。在线取证需要配置相应的浏览器与调试工具，详见 [工具路由与环境要求](references/mcp-routing-playbook.md)。

## 使用

在对话中指定 `$spider-king`，提供目标和你希望得到的结果。例如：

```text
使用 $spider-king 分析这个页面的列表接口。
目标页面：<URL>
需要字段：<字段列表>
请恢复请求与动态参数，交付可直接运行的 Python 采集入口。
```

也可以直接从已有材料开始：

```text
使用 $spider-king 分析这份 HAR 和 JS 文件。
找出签名的生成位置，并用固定样本验证本地实现。
```

提供已有请求、响应、脚本和错误现象，有助于缩小分析范围。Cookie、账号 Token 等敏感值应保留在本地。

## 目录与文档

| 位置 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 技能入口、分析路径与交付规则 |
| [agents/](agents/) | 编程助手的技能元数据 |
| [references/](references/) | 协议、会话、运行时与验证方法 |
| [references/profiles/](references/profiles/) | Hook、AST 还原与本地补环境工具 |
| [scripts/](scripts/) | 环境检查、证据处理、协议差分与项目脚手架 |
| [tests/](tests/) | 本地工具与固定样本回归测试 |

## 许可证

[MIT License](LICENSE)
