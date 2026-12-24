# 上线前检查清单

1. 备份：本次升级前已完成 `backup/2026-12-24_pre_upgrade/`（9.5 MB），并通过隔离恢复验证。
2. 域名：确认 `rigidluxe.com` DNS 指向 Cloudflare Pages 部署地址。
3. 环境变量：
   - `BREVO_API_KEY`
   - `BREVO_SENDER_EMAIL`
   - `QUOTE_TO_EMAIL`（默认 bpf2000@foxmail.com）
   - `ALLOW_ORIGIN`（默认 *）
4. 替换 `site/robots.txt` 为 `upgrade/_launch_robots.txt`。
5. 确认 `site/sitemap.xml` 无 `example.com` 占位。
6. 运行构建流水线：
   ```bash
   python build_site.py
   python audit_fix_patch.py
   node qa-check.js
   ```
7. Git push（当前本地未推送，需手动或重试）。
8. 用户确认：当前 `robots.txt` 仍禁止抓取，为测试环境安全设置。
