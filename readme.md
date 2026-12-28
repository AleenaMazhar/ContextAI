# ContextAI — LLM-Powered Conversational Chatbot

ContextAI is an interactive AI chatbot built with Python, Streamlit, and the Groq API. It provides conversational responses while maintaining conversation history, managing context, and allowing users to customize the assistant's behavior.

## Features

- **LLM Integration:** Generates AI responses using Groq API.
- **Conversation History:** Maintains previous messages for contextual conversations.
- **Context Window Management:** Controls the number of previous messages sent to the model.
- **Token Estimation:** Estimates token usage and displays context utilization.
- **Custom System Prompts:** Allows users to define the assistant's behavior.
- **Personality Presets:** Provides different assistant personalities.
- **Temperature Control:** Adjusts response creativity.
- **Conversation Export:** Downloads conversations in TXT and JSON formats.
- **Interactive UI:** Clean and responsive Streamlit interface.
- **Error Handling:** Handles API errors, connection issues, and rate limits.

## Tech Stack

- Python
- Streamlit
- Groq API
- Large Language Models (LLMs)
- tiktoken
- python-dotenv

## Project Structure

```text
ContextAI/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── services/
│   ├── __init__.py
│   ├── llm_service.py
│   ├── conversation_service.py
│   ├── token_service.py
│   └── export_utils.py
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AleenaMazhar/ContextAI.git
cd ContextAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Groq API key and model:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Get your API key from [Groq Console](https://console.groq.com/).

**Never commit your actual `.env` file or API key to GitHub.**

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How It Works

1. The user submits a message through the Streamlit interface.
2. The conversation service prepares the system prompt and recent conversation history.
3. The token service estimates context usage.
4. The LLM service sends the prepared messages to the Groq API.
5. The generated response is displayed in the chatbot interface.
6. Conversation history can be exported as TXT or JSON.

## Future Improvements

- Persistent conversation storage.
- User authentication.
- Multiple conversation sessions.
- Support for additional LLM providers.
- Retrieval-Augmented Generation (RAG).

## Author

**Aleena Mazhar**

- GitHub: [AleenaMazhar](https://github.com/AleenaMazhar)
- LinkedIn: [Aleena Mazhar](https://www.linkedin.com/in/aleena-mazhar-51481125b/)