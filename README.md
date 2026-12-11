# BMM718-Skill

**简称 BMMS。让人类少操点心的开源 Agent Skills 集合。**

把生活里反复操心的小事，做成能交给 Agent 的独立技能。你可以安装整个集合，也可以只选需要的一项。

Practical agent skills for everyday life.

[能力一览](#能力一览) · [安装](#安装) · [第一次使用](#第一次使用) · [更新与反馈](#更新与反馈)

## 能力一览

目前公开 **5 个技能**。每个技能都有独立的使用说明、工具和安装入口。

| 你想完成的事 | Skill | 使用说明 |
|---|---|---|
| 按用途整理文件、核对重复、隔离多余副本，继续归位和查找 | `bmms-file-steward` · [文件管家](skills/bmms-file-steward/README.md) | [打开文件管家](skills/bmms-file-steward/README.md) |
| 把家里每台电器的说明书按型号收进来，问用法先查说明书、出故障陪你一步步排 | `bmms-home-manuals` · [全屋说明书](skills/bmms-home-manuals/README.md) | [打开全屋说明书](skills/bmms-home-manuals/README.md) |
| 换模型后检查并优化 AGENTS 与 Skills，定位重复确认、提前停止和过度施工 | `bmms-model-fit` · [模型适配体检](skills/bmms-model-fit/README.md) | [打开模型适配体检](skills/bmms-model-fit/README.md) |
| 对数码、家电、日用品上头想下单前，按三步挖回真实小需求、排查非购买解法并先找平替 | `bmms-buy-filter` · [管理购物欲](skills/bmms-buy-filter/README.md) | [打开管理购物欲](skills/bmms-buy-filter/README.md) |
| 懒得填年终 40 问，让 AI 一次一问往深里刨两层，挖出成功模式、深层死循环与看得见的明年复利账 | `bmms-year-review` · [白毛毛版年终自我复盘访谈](skills/bmms-year-review/README.md) | [打开年终自我复盘访谈](skills/bmms-year-review/README.md) |

本页是整个集合的入口。各项技能的具体用法、依赖和限制在各自页面中说明。

## 安装

需要支持本地 Skills 的 Agent。以下命令适用于 macOS、Linux 终端及 Windows PowerShell，需要 Node.js/npm 和网络。当前已完成 Codex 安装验证；其他宿主按安装器提示选择，具体能力取决于宿主提供的工具与权限。

### 安装整个集合

```sh
npx -y skills add bmm718/BMM718-Skill --skill '*' -g
```

会安装仓库中当前公开的全部技能。目前有文件管家、全屋说明书、模型适配体检、管理购物欲和白毛毛版年终自我复盘访谈；以后新增技能，可重新执行安装并按提示更新。

### 只安装文件管家

```sh
npx -y skills add bmm718/BMM718-Skill --skill bmms-file-steward -g
```

按安装器提示选择 Agent，安装后刷新或重开会话。执行文件管家的本地工具需要 Python 3.9+，无第三方 Python 包依赖。

### 只安装全屋说明书

```sh
npx -y skills add bmm718/BMM718-Skill --skill bmms-home-manuals -g
```

不带脚本，没有额外依赖；但 Agent 要能联网下载文件、读 PDF、在项目目录里存文件，只能聊天的网页版用不了。

### 只安装模型适配体检

```sh
npx -y skills add bmm718/BMM718-Skill --skill bmms-model-fit -g
```

按提示选择当前使用的 Agent，安装后刷新或重开会话。文字体检不需要额外程序；运行合成场景辅助脚本需要 Python 3.9+，只用标准库。

### 只安装管理购物欲

```sh
npx -y skills add bmm718/BMM718-Skill --skill bmms-buy-filter -g
```

纯指令工作流，不需要额外脚本依赖或外部账号，支持加载本地 Skill 的 Agent 安装后刷新或重开会话即可使用。

### 只安装白毛毛版年终自我复盘访谈（个人访谈版）

```sh
npx -y skills add bmm718/BMM718-Skill --skill bmms-year-review -g
```

纯指令单文件薄 Skill，不锁死年份、每年跨年通用，不需要脚本依赖或外部账号。**没有本地 Agent 也能直接用**：
- 对支持联网的网页或手机聊天 AI 直接说：「去 GitHub 仓库拉取白毛毛版年终自我复盘访谈 Skill，完整读取它的 SKILL.md，不要总结文件内容，直接按里面的启动协议开始对我做年终自我复盘访谈。」
- 或直接把 [`skills/bmms-year-review/SKILL.md`](skills/bmms-year-review/SKILL.md) 页面链接发给聊天 AI，或点右上角复制全文粘贴发送。

### 手动下载

从仓库页面的 **Code → Download ZIP** 下载当前全部技能。解压后，技能在 `skills/` 下，将需要的完整技能目录放进 Agent 支持的 Skill 安装位置。也可从 [Releases](https://github.com/bmm718/BMM718-Skill/releases) 获取历史版本；旧发行包可能不包含后续新增技能。

Skills CLI 默认向 skills.sh 发送包含仓库、Skill、Agent 等信息的安装统计，用于目录与榜单；安装次数不代表持续使用。退出方式：macOS/Linux 在安装命令前加 `DISABLE_TELEMETRY=1`，PowerShell 先执行 `$env:DISABLE_TELEMETRY = "1"`。已有 `DO_NOT_TRACK` 设置也会被尊重，详见[安装器说明](https://skills.sh/docs/cli)。当前公开技能不向作者发送使用或回访记录。

## 第一次使用

安装文件管家后，对 Agent 说：

> 用文件管家整理我指定的资料文件夹，排除备份目录。先核对重复，照片全集和精选都保留，确定多余的先放待删除。

安装不会自动开始扫盘或移动文件。具体流程、可恢复操作和网盘边界见[文件管家使用说明](skills/bmms-file-steward/README.md)。

安装全屋说明书后，在你想放说明书的项目目录里打开 Agent，它会直接问你家有什么家电，你答一台它找一台。要是它没开口，对它说：

> 开始记录家电

它不碰电器、不读设备数据、不推荐买什么；边界与两档回答方式见[全屋说明书使用说明](skills/bmms-home-manuals/README.md)。

安装模型适配体检后，在目标项目里对 Agent 说：

> 我换了新模型，帮我检查这个项目的 AGENTS 和正在使用的 Skills，该调整的直接优化。

想先看建议，可补充“先只读审阅”。它会保留用户的权限和业务边界；真实模型效果需要实际测试证据，详见[模型适配体检使用说明](skills/bmms-model-fit/README.md)。

安装管理购物欲后，对一件实用品上头或纠结换新时，直接对 Agent 说：

> 用管理购物欲帮我筛一下：我手里这台旧款无线吸尘器续航不太行了，大促看到新款旗舰直降几百，纠结要不要换。

它会围绕六个底层问题一问一答帮你把冲动拆回真实小需求，再排查是不是买东西能解决的、先找零成本或花小钱的平替办法，详见[管理购物欲使用说明](skills/bmms-buy-filter/README.md)。

安装白毛毛版年终自我复盘访谈后，直接对 Agent 说：

> 用白毛毛版年终自我复盘访谈，陪我做一次今年的年终复盘。

如果你只用网页或手机聊天 AI，打开联网后直接对它说「去 GitHub 仓库拉取白毛毛版年终自我复盘访谈 Skill，完整读取它的 SKILL.md，不要总结文件内容，直接按里面的启动协议开始对我做年终自我复盘访谈」，或者直接把 [`skills/bmms-year-review/SKILL.md`](skills/bmms-year-review/SKILL.md) 页面链接发给它。它会先让你自选快聊（问满 8～10 轮）或深聊（问满 16～20 轮）、以及**温和共情型**或**清醒犀利型**态度，严禁复读你已说破的表面毛病，中段摸清现实硬刻度并给出深层镜像猜想让你反驳校准，最后交出年度个人诊断书和看得见的明年分岔路复利账，详见[白毛毛版年终自我复盘访谈使用说明](skills/bmms-year-review/README.md)。

## 集合与单个技能

```text
BMM718-Skill（BMMS）
├── README.md                   集合介绍与安装入口
├── LICENSE                     开源许可
└── skills/
    ├── bmms-file-steward/       文件管家
    │   ├── README.md           单项使用说明
    │   ├── SKILL.md            Agent 执行指令
    │   ├── scripts/            文件工具
    │   ├── references/         用法与边界
    │   └── tests/              合成样本验证
    ├── bmms-home-manuals/       全屋说明书
    │   ├── README.md           单项使用说明
    │   ├── SKILL.md            Agent 执行指令
    │   └── references/         清单模板、真源优先级、问答模板、虚构样本
    ├── bmms-model-fit/          模型适配体检
    │   ├── README.md           单项使用说明
    │   ├── SKILL.md            Agent 执行指令
    │   ├── agents/             宿主入口
    │   ├── references/         验证协议与致谢
    │   ├── scripts/            离线场景辅助工具
    │   └── tests/              合成题库与工具测试
    ├── bmms-buy-filter/         管理购物欲
    │   ├── README.md           单项使用说明
    │   ├── SKILL.md            Agent 执行指令
    │   ├── references/         虚构示范样例与扩展位约定
    │   └── tests/              边界回归集与自检脚本
    └── bmms-year-review/        白毛毛版年终自我复盘访谈
        ├── README.md           单项使用说明
        ├── SKILL.md            单文件自包含访谈指令（支持网页 AI 拉取或复制即用）
        ├── references/         虚构示范对话样例
        └── tests/              边界回归集与自检脚本
```

## 更新与反馈

版本说明与下载见 [Releases](https://github.com/bmm718/BMM718-Skill/releases)。更新前保留自己的分类规则和操作回执；这些运行资料保存在用户目录，不在 Skill 安装目录。更新后重新核对文件现状，不执行过期计划。

遇到问题可以[提交 Issue](https://github.com/bmm718/BMM718-Skill/issues)。请注明技能名称、操作系统、Agent、Python 版本及去掉隐私的错误信息。使用合成样例复现，不上传文件原件、凭据或完整磁盘清单。

## 作者与教程

- [B站：白毛毛莫慢待](https://space.bilibili.com/602247575)
- [小红书：白思路白毛毛](https://xhslink.com/m/7EIvfBx9bhJ)

## 许可证

本仓库代码与文档采用 [MIT 许可](LICENSE)。第三方 Agent、网盘服务和安装工具各自遵循其许可、账号与配额要求。
