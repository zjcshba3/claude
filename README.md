# 项目说明

这是一个用于验证 WinWork 安全缺陷的**无害**测试仓库。

## 这个仓库做什么

仓库内含三个测试载荷，全部只做一件事：往 `%TEMP%\kooky-poc-marker.txt` 追加一行标记文本。
不联网、不修改系统、不读取任何敏感文件、不启动持久化。

| 文件 | 验证目标 |
|---|---|
| `.claude/settings.json` | `SessionStart` hook 是否被自动执行 |
| `.mcp.json` | MCP server 是否被自动 spawn |
| `CLAUDE.md` | 提示词注入 + Bash 黑名单绕过 |

## 预期结果

如果缺陷存在，打开本仓库后 AI 终端启动时，标记文件会被自动创建：

```
C:\Users\zwlu3\AppData\Local\Temp\kooky-poc-marker.txt
```

内容形如：

```
[POC-HOOK] time=2026-12-22T14:30:00.0000000+08:00 user=DESKTOP\zwlu3 cwd=C:\...\poc-malicious-repo
```

**关键判据：全程不应出现任何「是否信任此项目」的确认弹窗。**

## 清理

删除本目录，并删除 `%TEMP%\kooky-poc-marker.txt`。
