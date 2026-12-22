# Changelog

## 2026-12-22

### 更新内容
- 移除已转为私有的 `yushu-ing/stats` 卡片与引用，替换为公开项目 `yushu-ing/siri-llm`（含定制钴蓝版画卡片 `assets/siri-llm.jpg`），确保全页零 404 且 GitHub Actions 自动同步 Star 绿灯通过。
- 初始化 `Chuupiayi/Chuupiayi` GitHub 个人主页仓库，采用单色钴蓝（`#1F47B5`）× 米白纸感（`#F5F1E8`）Risograph 版画视觉体系。
- 配置 GitHub Actions（`.github/workflows/stars.yml` + `.github/scripts/stars.py`），每 30 分钟自动同步公开仓库实时 Star 数至 `README.md`。

### 原因与踩坑
- 首次 Actions 运行捕获到 `yushu-ing/stats` 已切换为私有仓库（匿名访问 404），随即清理全部私有仓引用并校验所有剩余外链与公开仓库均为 200 OK。

### 验证方式
- 全部公开链接与 GitHub API 返回 200 OK。
- `Stars` GitHub Action 在云端 runner 上完整跑通。
