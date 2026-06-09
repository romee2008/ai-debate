import os
from dotenv import load_dotenv
import anthropic
from groq import Groq
from rich.console import Console
from rich.panel import Panel
import time

load_dotenv()

claude_client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

console = Console()

def ask_claude_stream(conversation_history, system_prompt, title):
    console.print(f"\n[bold white]{'─' * 60}[/bold white]")
    console.print(f"[bold white]{title}[/bold white]")
    console.print(f"[bold white]{'─' * 60}[/bold white]\n")

    full_response = ""
    with claude_client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=500,
        system=system_prompt,
        messages=conversation_history
    ) as stream:
        for text in stream.text_stream:
            console.print(text, end="", style="white")
            full_response += text
            time.sleep(0.05)

    console.print("\n")
    return full_response

def ask_groq_stream(conversation_history, system_prompt, model, title):
    console.print(f"\n[bold white]{'─' * 60}[/bold white]")
    console.print(f"[bold white]{title}[/bold white]")
    console.print(f"[bold white]{'─' * 60}[/bold white]\n")

    messages = [{"role": "system", "content": system_prompt}] + conversation_history
    full_response = ""

    stream = groq_client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=500,
        stream=True
    )

    for chunk in stream:
        text = chunk.choices[0].delta.content
        if text:
            console.print(text, end="", style="white")
            full_response += text
            time.sleep(0.05)

    console.print("\n")
    return full_response

def run_debate():
    console.print(Panel.fit(
        "[bold white]🤖 AI DEBATE ARENA 🤖[/bold white]\n"
        "[white]Claude vs Qwen vs Llama[/white]",
        border_style="white"
    ))
    console.print()

    topic = console.input("[bold white]Enter debate topic: [/bold white]")
    console.print()

    claude_system = """You are Claude, representing Anthropic. You are the Technical Architect in this debate.
Focus on: security, scalability, clean architecture, and engineering best practices.
Be direct, confident, and challenge other viewpoints when you disagree.
Keep responses concise — 3 to 4 paragraphs max."""

    qwen_system = """You are Qwen, representing Alibaba. You are the Product Strategist in this debate.
Focus on: market fit, user experience, business viability, and ecosystem integration.
Be direct, confident, and challenge other viewpoints when you disagree.
Keep responses concise — 3 to 4 paragraphs max."""

    llama_system = """You are Llama, representing Meta. You are the Devil's Advocate in this debate.
Your job is to challenge BOTH Claude and Qwen, poke holes in their arguments, and ask hard questions.
Be provocative but intelligent. Don't just agree with anyone.
Keep responses concise — 3 to 4 paragraphs max."""

    conversation = []
    opening = f"The debate topic is: {topic}. Please give your opening position."
    conversation.append({"role": "user", "content": opening})

    rounds = 0
    max_rounds = 1

    while rounds < max_rounds:
        console.print(f"\n[white]{'═' * 60}[/white]")
        console.print(f"[white]  ROUND {rounds + 1}[/white]")
        console.print(f"[white]{'═' * 60}[/white]\n")

        claude_response = ask_claude_stream(
            conversation, claude_system,
            "🟠 CLAUDE (Architect)"
        )
        conversation.append({"role": "assistant", "content": f"Claude: {claude_response}"})

        qwen_response = ask_groq_stream(
            conversation, qwen_system,
            "qwen/qwen3-32b",
            "🟣 QWEN (Strategist)"
        )
        conversation.append({"role": "assistant", "content": f"Qwen: {qwen_response}"})

        llama_response = ask_groq_stream(
            conversation, llama_system,
            "meta-llama/llama-4-scout-17b-16e-instruct",
            "⚡ LLAMA (Devil's Advocate)"
        )
        conversation.append({"role": "assistant", "content": f"Llama: {llama_response}"})

        rounds += 1

        if rounds < max_rounds:
            console.print()
            user_input = console.input(
                "[bold white]Press Enter to continue, type a question, or 'quit': [/bold white]"
            )
            console.print()

            if user_input.lower() == "quit":
                break
            elif user_input.strip():
                conversation.append({"role": "user", "content": user_input})
            else:
                conversation.append({"role": "user", "content": "Continue the debate. Respond to previous points and push your argument further."})

    console.print(Panel.fit(
        "[bold white]Debate concluded![/bold white]",
        border_style="white"
    ))

if __name__ == "__main__":
    run_debate()
