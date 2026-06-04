# app-market-review

面向独立开发者和中小团队的**多平台应用市场审核 Skill**（Claude Code / Codex 通用），覆盖：

- **Apple App Store**（iOS/iPadOS/macOS）
- **华为应用市场**
- **小米应用商店**
- **vivo 应用商店**
- **OPPO 软件商店**

## 这是什么

一个技能框架，自动检测你的项目类型（Flutter / iOS 原生 / Android 原生），加载对应平台的审核规则包，跑全量自动审查，输出逐项修改建议。

核心设计：**平台驱动框架 + 可插拔规则包**——框架只管审查流程，每个市场的审核规则独立维护。

## 快速开始

```bash
git clone https://github.com/BestAatroxCN/app-market-review.git ~/code/app-market-review
mkdir -p ~/.claude/skills
ln -s ~/code/app-market-review/skills/app-market-review ~/.claude/skills/
```

自然语言触发：
- "帮我的项目做一次上架审查"
- "检查这个 App 能不能提交华为市场"
- "帮我修复第 3 项审核问题"
- "生成所有市场的审核截图规格"

## 仓库布局

```
app-market-review/
├── README.md
├── .gitignore
└── skills/app-market-review/
    ├── SKILL.md                    # 入口路由
    ├── workflow.md                 # 通用审查工作流
    ├── project-detection.md        # 项目类型检测
    ├── platforms/                  # 规则包
    │   ├── _template/              # 规则包模板
    │   ├── appstore/
    │   ├── huawei/
    │   ├── xiaomi/
    │   ├── vivo/
    │   └── oppo/
    ├── scripts/                    # 通用检查脚本
    └── templates/                  # 报告模板
```

## 审查流程

```
项目检测 → 目标市场确认 → 全量自动扫描 → 输出报告 → 逐项修复
```

## 贡献

欢迎贡献新平台规则包。参考 `_template/` 下的模板，PR 提交到 `platforms/<平台名>/`。

## License

[MIT](LICENSE) © 2026 xieyuan
