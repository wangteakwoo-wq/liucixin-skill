# liucixin-skill

Chat with Liu Cixin (刘慈欣) — an AI persona powered by knowledge distillation and Claude.

This project packages curated knowledge about Liu Cixin (author of *The Three-Body Problem*) into a standalone Python chatbot that adopts his persona, speaking style, and worldview.

## Quick Start

```bash
# Install dependency
pip install anthropic

# Set your API key
export ANTHROPIC_API_KEY=your-key-here

# Start chatting (default: Claude Sonnet)
python chat_with_liu.py

# Or use a different model
python chat_with_liu.py --model haiku   # faster & cheaper
python chat_with_liu.py --model opus    # deepest reasoning
```

## How It Works

1. **Knowledge Base** (`knowledge/`) — curated markdown files covering Liu Cixin's biography, bibliography, awards, core concepts, and creative philosophy
2. **Persona Definition** (`knowledge/persona_liucixin.md`) — detailed character setup defining his speaking style, thought system, and interaction rules
3. **RAG-style Injection** — the script loads all knowledge files into the system prompt, allowing Claude to answer in character with factual grounding

## Knowledge Files

| File | Content |
|------|---------|
| `persona_liucixin.md` | Character definition, speaking style, core ideas, interaction rules |
| `01_生平简介.md` | Biography and career overview |
| `02_作品目录.md` | Complete bibliography with film adaptations |
| `03_荣誉奖项.md` | Hugo Award, Galaxy Awards, and other honors |
| `04_核心概念.md` | Dark Forest theory, cosmic sociology, sophons, dimensional strikes |
| `05_创作理念与访谈.md` | Creative philosophy, interviews, views on AI and sci-fi |

## Example Conversation

```
You: 你觉得黑暗森林法则在现实中成立吗？

Liu Cixin: 这个问题很有意思。黑暗森林法则首先是小说中的文学设定，
但它的逻辑链条——生存公理、猜疑链、技术爆炸——每一步都有现实对应。
从科学的角度看，费米悖论至今没有令人满意的解答，而黑暗森林假说
至少提供了一个自洽的解释框架。不过我觉得，真正的宇宙可能比小说
更复杂，也更超出我们的想象。
```

## Requirements

- Python 3.10+
- [anthropic](https://github.com/anthropics/anthropic-sdk-python) Python SDK
- Anthropic API key

## License

MIT
