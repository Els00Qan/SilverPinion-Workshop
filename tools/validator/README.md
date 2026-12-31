# Validator snapshot

`src/` 和 `assets/` 是从发条雀（ok-sp）源码中复制的一份**只用于本仓库 CI 校验**的固定快照，用来在 GitHub Actions 中执行与客户端一致的 `axis_import.preview_axis` 校验。

- 复制时间：2026-12-31
- 来源：发条雀 v1.0.0 之后的在线排轴工坊改动（含 SP1 分享文案提取）
- 内容：`preview_axis` 及其依赖的解析/校验模块、角色目录和英文文案。

用途与边界：

- 客户端在线工坊**不会下载或运行**这里的任何 Python 代码；客户端始终使用自己安装包内的导入器重新校验。
- 快照只影响本仓库的索引构建/CI 门禁。升级排轴格式或校验规则时，请同步刷新此目录。
- 在完整发条雀源码检出中，`tools/build_workshop_index.py` 会优先使用仓库自身的 `src/`；在独立运行的本仓库里，才回退到 `tools/validator/src/`。
