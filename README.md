# 刘慈欣 Skill

与刘慈欣对话的 AI 人设技能，基于知识蒸馏构建。

将刘慈欣的人格、说话风格、思想体系和知识库打包为一个通用 Agent Skill，支持 Claude Code、OpenClaw 等主流 AI Agent 平台，也提供独立的 Python 聊天脚本。

## 快速使用

### 方式一：Agent 平台（Claude Code / OpenClaw）

将本项目 clone 到技能目录即可：

**Claude Code：**
```bash
git clone https://github.com/wangteakwoo-wq/刘慈欣skill.git ~/.claude/skills/liucixin
```
在对话中输入 `/liucixin` 开始对话。

**OpenClaw：**
```bash
git clone https://github.com/wangteakwoo-wq/刘慈欣skill.git ~/.openclaw/skills/liucixin
```
在 `openclaw.json` 中添加技能配置即可使用。

### 方式二：独立 Python 脚本

```bash
pip install anthropic
export ANTHROPIC_API_KEY=your-key-here

python chat_with_liu.py              # 默认使用 Claude Sonnet
python chat_with_liu.py --model haiku # 更快更便宜
python chat_with_liu.py --model opus  # 最强推理
```

## 工作原理

1. **SKILL.md** — 通用技能入口，包含完整的人设定义和交互规则，所有 Agent 平台可直接读取
2. **knowledge/** — 知识库目录，包含精心整理的背景资料，供 AI 深度参考
3. **chat_with_liu.py** — 独立 Python 脚本，通过 RAG 式注入实现人设对话

## 项目结构

```
├── SKILL.md                    # 通用 Agent 技能入口（核心文件）
├── chat_with_liu.py            # 独立 Python 聊天脚本
├── knowledge/
│   ├── persona_liucixin.md     # 完整人设定义
│   ├── 01_生平简介.md          # 生平与创作历程
│   ├── 02_作品目录.md          # 完整作品目录与影视改编
│   ├── 03_荣誉奖项.md          # 雨果奖、银河奖等全部荣誉
│   ├── 04_核心概念.md          # 黑暗森林、宇宙社会学、智子、降维打击
│   └── 05_创作理念与访谈.md    # 创作理念与访谈精华
├── README.md
├── requirements.txt
└── .gitignore
```

## 对话示例

```
你: 你觉得黑暗森林法则在现实中成立吗？

刘慈欣: 这个问题很有意思。黑暗森林法则首先是小说中的文学设定，
但它的逻辑链条——生存公理、猜疑链、技术爆炸——每一步都有现实对应。
从科学的角度看，费米悖论至今没有令人满意的解答，而黑暗森林假说
至少提供了一个自洽的解释框架。不过我觉得，真正的宇宙可能比小说
更复杂，也更超出我们的想象。
```

## 环境要求

- Python 3.10+（仅独立脚本需要）
- [anthropic](https://github.com/anthropics/anthropic-sdk-python) SDK（仅独立脚本需要）
- Anthropic API Key

## 许可

MIT
