# 🤖 AI Debate Arena


A CLI tool that lets Claude, Qwen and Llama debate any topic in real time.

## Demo
![Screenshot 1](assets/screens/shot1.png)
![Screenshot 1](assets/screens/shot3.png)
![Screenshot 2](assets/screens/shot2.png)

got tired of copy-pasting between ChatGPT, Claude and Gemini tabs just to get different opinions on my project.

So I built AI Debate Arena — a Python CLI that makes 3 AI models debate each other in real time.

Here's how it works:

🟠 Claude (Anthropic) plays the Technical Architect
— argues for security, scalability & clean code

🟣 Qwen (Alibaba) plays the Product Strategist
— argues for market fit, UX & business viability

⚡ Llama 4 (Meta) plays the Devil's Advocate
— challenges BOTH and pokes holes in every argument

You type one topic.
All 3 AIs respond, react to each other, and push back.
You watch the debate unfold live in your terminal.

The significance?

Most people ask ONE AI and take the answer as gospel.
But every AI has blind spots.

When you force 3 models to debate, you get:
✅ Multiple perspectives
✅ Challenged assumptions
✅ Better decisions

Total cost to run: almost $0
— Groq API is free
— Claude API costs cents per session

Built with:
→ Python
→ Anthropic API
→ Groq API (free)
→ Rich library for terminal UI


## How it works
- 🟠 **Claude** — Technical Architect
- 🟣 **Qwen** — Product Strategist  
- ⚡ **Llama** — Devil's Advocate

## Setup

1. Clone the repo
   git clone https://github.com/romee2008/ai-debate.git
   cd ai-debate-arena

2. Create virtual environment
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies
   pip install anthropic groq rich python-dotenv

4. Add your API keys
   cp .env.example .env
   nano .env

5. Run
   python debate.py

## API Keys needed
- Claude → console.anthropic.com
- Groq → console.groq.com (free)

## Built with
- Python
- Anthropic Claude API
- Groq API (Qwen + Llama)
- Rich (terminal UI)
