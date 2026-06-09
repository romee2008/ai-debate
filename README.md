# 🤖 AI Debate Arena

A CLI tool that lets Claude, Qwen and Llama debate any topic in real time.

## Demo
![Screenshot 1](assets/screens/shot1.png)
![Screenshot 1](assets/screens/shot3.png)
![Screenshot 2](assets/screens/shot2.png)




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
