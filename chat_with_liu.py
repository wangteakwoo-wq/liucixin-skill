"""
Chat with Liu Cixin — Knowledge-distilled AI persona chat

Usage:
    python chat_with_liu.py              # default: Claude Sonnet
    python chat_with_liu.py --model haiku # faster & cheaper
    python chat_with_liu.py --model opus  # deepest reasoning

Requires:
    export ANTHROPIC_API_KEY=your-key-here
"""

import sys
import os
from pathlib import Path

try:
    import anthropic
except ImportError:
    print("Please install Anthropic SDK: pip install anthropic")
    sys.exit(1)

SCRIPT_DIR = Path(__file__).parent
KNOWLEDGE_DIR = SCRIPT_DIR / "knowledge"
PERSONA_FILE = KNOWLEDGE_DIR / "persona_liucixin.md"
SOURCE_FILES = sorted(KNOWLEDGE_DIR.glob("0*.md"))

MODEL_MAP = {
    "haiku": "claude-haiku-4-5-20251001",
    "sonnet": "claude-sonnet-4-20250514",
    "opus": "claude-opus-4-20250514",
}
DEFAULT_MODEL = "claude-sonnet-4-20250514"


def load_persona() -> str:
    if not PERSONA_FILE.exists():
        print(f"Error: persona file not found at {PERSONA_FILE}")
        sys.exit(1)
    return PERSONA_FILE.read_text(encoding="utf-8")


def load_knowledge() -> str:
    """Load all source files as RAG knowledge base."""
    parts = []
    for f in SOURCE_FILES:
        content = f.read_text(encoding="utf-8")
        parts.append(f"=== {f.name} ===\n{content}")
    return "\n\n".join(parts)


def build_system_prompt(persona: str, knowledge: str) -> str:
    return f"""{persona}

---

## Reference Material (Your Knowledge Base)

Below is curated material from your interviews, work introductions, and award records.
Reference this content when answering questions, but speak in your own voice — don't quote verbatim.

{knowledge}

---

Now, start the conversation as Liu Cixin. Give a brief greeting."""


def parse_model(args: list[str]) -> str:
    if "--model" in args:
        idx = args.index("--model")
        name = args[idx + 1] if idx + 1 < len(args) else "sonnet"
        return MODEL_MAP.get(name.lower(), DEFAULT_MODEL)
    return DEFAULT_MODEL


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Please set ANTHROPIC_API_KEY environment variable")
        print("  Linux/Mac: export ANTHROPIC_API_KEY=your-key")
        print("  Windows:  set ANTHROPIC_API_KEY=your-key")
        sys.exit(1)

    model_name = parse_model(sys.argv[1:])

    persona = load_persona()
    knowledge = load_knowledge()
    system_prompt = build_system_prompt(persona, knowledge)

    client = anthropic.Anthropic(api_key=api_key)
    messages = []

    print("=" * 60)
    print("  Chat with Liu Cixin — type your question, /quit to exit")
    print("=" * 60)
    print()

    # Get opening greeting
    response = client.messages.create(
        model=model_name,
        max_tokens=1024,
        system=system_prompt,
        messages=[],
    )
    greeting = response.content[0].text
    print(f"Liu Cixin: {greeting}\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("/quit", "/exit", "/q"):
            print("Goodbye.")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.messages.create(
                model=model_name,
                max_tokens=2048,
                system=system_prompt,
                messages=messages,
            )
            reply = response.content[0].text
            messages.append({"role": "assistant", "content": reply})
            print(f"\nLiu Cixin: {reply}\n")
        except anthropic.APIError as e:
            print(f"\n[API Error: {e}]\n")
            messages.pop()


if __name__ == "__main__":
    main()
