# 发条雀 · SilverPinion · 在线排轴工坊

[![Build workshop index](https://github.com/Els00Qan/SilverPinion-Workshop/actions/workflows/build-index.yml/badge.svg)](https://github.com/Els00Qan/SilverPinion-Workshop/actions/workflows/build-index.yml)

本仓库是「发条雀 · SilverPinion」客户端「排轴工坊 → 在线工坊」的**纯数据静态源**。

客户端只读取索引和排轴数据（助手原生 JSON 或 B 站排轴工具导出的 `SP1-...` 分享码），并在本机用 `axis_import.preview_axis` 重新校验、转译和预览。**客户端不会下载或执行本仓库中的任何代码。**

当前为第一期：所有内容都是声明式 JSON 数据，没有服务端、账号、数据库或远程执行。

## 在线索引地址

| 用途 | 地址 |
|---|---|
| GitHub Raw（主源） | `https://raw.githubusercontent.com/Els00Qan/SilverPinion-Workshop/main/index.json` |
| jsDelivr（备用源） | `https://cdn.jsdelivr.net/gh/Els00Qan/SilverPinion-Workshop@main/index.json` |

客户端默认按 `workshop_client.DEFAULT_MIRRORS` 的顺序尝试上面两个镜像；全部失败时，如果本机已有缓存（运行目录下的 `workshop_cache.json`，通常是 `runtime/workshop_cache.json`），会自动进入离线模式。父页面仍可通过 `workshop_mirrors` 覆盖镜像列表。

> jsDelivr 对 `@main` 引用有缓存，更新可能延迟；主源始终以 GitHub `main` 的最新提交为准。

## 客户端使用

1. 打开发条雀的「排轴」页，点击「排轴工坊」。
2. 点击搜索框旁的「在线工坊」。
3. 拉取到的条目会与本地轴、入门模板共用搜索框，可按标题、作者、角色、标签筛选。
4. 选中在线条目可看到作者、版本、简介和实时转译预览；点击「安装并使用」后走客户端现有的安全入库流程。

## 仓库结构

```text
.
├── rotations/                 # 投稿源文件：每套轴一个 JSON
├── index.json                 # 自动生成：带 sha256 和原生 payload 的索引
├── tools/
│   ├── build_workshop_index.py  # 校验 rotations 并生成 index.json
│   ├── index_unchanged.py       # CI 判断索引是否真的需要提交
│   ├── requirements.txt         # 校验器最小依赖
│   └── validator/               # 校验器快照（仅供本仓库 CI 使用）
└── .github/workflows/build-index.yml
```

`tools/validator/` 是发条雀严格导入器的固定快照，用于在没有客户端源码的 CI 环境里执行同一套 `preview_axis` 校验。客户端自身仍会在每次预览/安装前重新校验，因此不会依赖本仓库里的校验代码。

## 投稿格式

把一套轴写成 `rotations/<id>.json`，然后提交 Pull Request。索引由 Actions 自动重建，**不需要手动编辑 `index.json`**。

### 助手原生 JSON

导出方式：在客户端排轴工坊里打开本地轴，点击「复制分享 JSON」；把对象放进 `payload`：

```json
{
  "id": "my-party-axis",
  "title": "我的四人轴",
  "author": "你的昵称",
  "tags": ["四人循环", "入门"],
  "version": "1.0.0",
  "updated_at": "2026-12-31",
  "description": "一句话说明这套轴的用法或适用场景。",
  "payload": {
    "version": 3,
    "entry": "switch(1501)",
    "opener": 0,
    "roles": {
      "1501": {"script": "if_(E, E, wait(0.55)), if_(Q, Q, wait(0.8)), l_click, wait(0.22), l_click, wait(0.22), switch(1011)"},
      "1011": {"script": "if_(E, E, wait(0.55)), if_(Q, Q, wait(0.8)), l_click, wait(0.22), l_click, wait(0.22), switch(1505)"},
      "1505": {"script": "if_(E, E, wait(0.55)), if_(Q, Q, wait(0.8)), l_click, wait(0.22), l_click, wait(0.22), switch(1502)"},
      "1502": {"script": "if_(E, E, wait(0.55)), if_(Q, Q, wait(0.8)), l_click, wait(0.22), l_click, wait(0.22), switch(1501)"}
    },
    "name": "我的四人轴"
  }
}
```

`payload` 必须是完整的四人轴：四名角色脚本，或四人的 `timeline`，并满足客户端版本 3 的全部安全限制。

### B 站排轴工具 SP1 分享码

把从 B 站排轴工具（Silver Palace Lab）导出的分享码填进 `sp1`：

```json
{
  "id": "bili-20261231-demo",
  "title": "B 站四人轴示例",
  "author": "分享者昵称",
  "tags": ["B站", "速切"],
  "version": "1.0.0",
  "updated_at": "2026-12-31",
  "description": "来自 B 站排轴工具的 SP1 分享码。",
  "sp1": "SP1-..."
}
```

- 推荐只填完整的 `SP1-...` 分享码；带说明文字或分享链接时客户端也能自动提取，但索引里保存的是该文本本身。
- 当前索引构建与在线预览使用导入器的默认严格模式，**不启用** `_long_` / `_hold_` 长按技能自动估算。含这类动作的 SP1 轴会校验失败；请先在客户端确认可转译后再投稿（客户端后续若提供相应开关，再同步更新索引校验）。
- 奇袭技、助战、处决等动作是否转换为输入，仍遵循客户端导入器当前的默认规则。

### 字段说明

| 字段 | 说明 |
|---|---|
| `id` | 必填，唯一短标识，建议小写英文、数字、连字符；也是文件名 |
| `title` | 必填，显示名称 |
| `author` | 投稿者/作者署名，默认「社区作者」 |
| `tags` | 字符串数组，参与搜索 |
| `version` | 自身版本号，推荐语义化版本，默认 `1.0.0` |
| `updated_at` | `YYYY-MM-DD`，不填则取构建当天 |
| `description` | 简介，显示在预览区并参与搜索 |
| `payload` / `sp1` | 二选一；分别对应原生轴对象和 SP1 分享码 |

四条角色由校验器从排轴内容中解析，不能靠手工 `roles` 字段绕过。`index.json` 中会写入解析后的 `roles`、`source_type` 和 `sha256`。

## 本地校验与构建

需要 Python 3.12：

```powershell
python -m pip install --no-deps -r tools/requirements.txt
python tools/build_workshop_index.py --rotations-dir rotations --out index.json
```

索引会写入客户端原生 `payload` 或 `sp1`；无需额外的 `payload_url`，因此任一镜像单独提供 `index.json` 就能完成拉取和预览。

## 自动化

`.github/workflows/build-index.yml`：

- Pull Request / push：严格校验 `rotations/` 中每个文件。
- `main` 分支：校验通过后自动重建 `index.json`，仅当排轴内容变化时提交（只有 `generated_at` 时间戳变化不会产生空提交）。
- 也可在 Actions 页面手动运行 workflow。

## 投稿须知

- 只提交你有权分享的排轴内容；不要包含个人信息、付费内容或他人未公开的轴。
- 首发种子是客户端内置的三套四人入门循环（灰姑娘队、侦探队、梭闪/菲斯队），用于验证从静态索引到客户端预览/安装的完整链路；后续欢迎提交真实社区轴和 B 站 SP1 分享码。
- 排轴只是按键顺序与节奏记录，实际效果会受角色练度、帧率、延迟、敌人动作等影响，请在游戏内自行验证。
- 本仓库未附开源许可证；如需转载或批量使用，请先联系维护者。发现侵权或失效内容请开 Issue。
- 本仓库是玩家维护的第三方数据源，与《白银之城》官方、哔哩哔哩及 B 站排轴工具无关；请遵守游戏规则，使用风险自负。
