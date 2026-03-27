# LangChain Prompts Demo

This folder contains small Python examples showing how to use LangChain (with the `langchain_core` and `langchain_groq` backends) to build prompt templates, conversational agents, and stateful chat flows.

## 🌟 Overview

Key ideas demonstrated in this project:

- Prompt engineering using `PromptTemplate` and `ChatPromptTemplate`.
- System/Human/AI message separation for chain-of-thought prompt control.
- Chat history persistence and placeholder usage via `MessagesPlaceholder`.
- Streamlit UI integration for interactive generation.
- Template saving/loading to JSON.


## 📄 File-by-file explanation

### `chat_prompt_template`

- Uses `ChatPromptTemplate` from `langchain_core.prompts`.
- Declares a simple system + human template with variables:
  - `{domain}` (system role text)
  - `{topic}` (human query)

- `invoke` builds the final prompt string replacing placeholders.

Concept
- Chat prompt templates represent role-specific instruction sequences.
- Good for multi-turn chat agents that need a stable system persona + dynamic user content.

Use-case
- A domain-specific assistant (e.g., cricket coach) where the system message is set once and the question is changed.


### `chatbot.py`

- Instantiates `ChatGroq` model `llama-3.1-8b-instant` with temperature and max tokens.
- Starts a CLI loop: reads input, appends `HumanMessage`, generates, appends `AIMessage`.
- Keeps interaction state in `chat_history` list.

Concept
- Stateful chat where each new request is conditioned on the complete conversation.
- Message objects carry explicit roles, which is important for modern LLMs.

Use-case
- Minimal interactive chatbot for demos, testing model behavior when context accumulates.


### `prompt_template.py`

- Uses `PromptTemplate` to generate text from an explicit template:
  - `Greet this person in 5 languages. The name of the person is {name}`
- Calls `invoke({'name':'nitish'})` and then `model.invoke(prompt)`.

Concept
- Non-chat prompt templates (single-turn) with input variables.
- Good for structured task prompting and repeated substitution.

Use-case
- Automated multi-language greeting generation by feeding user name.


### `prompt_generator.py`

- Builds an advanced template with nested instructions and structure for summarizing research papers.
- Defines:
  - `paper_input`, `style_input`, `length_input` variables
  - clear fallback behavior: `Insufficient information available`
  - math details + analogies
- Saves template to `template.json` with `template.save`.

Concept
- Complex prompt design (instruction scaffolding + quality constraints).
- Persuades LLM to produce consistent formatting and guardrails.

Use-case
- Batch generation or UI-backed summarization where template is reused across papers.


### `prompt_ui.py`

- Streamlit app using `ChatGroq` + loaded `template.json`.
- UI controls:
  - paper selection
  - explanation style selection
  - explanation length selection
- On button click: chain template pipeline with model: `template | model` and `invoke`.

Concept
- Visual prompt engineering interface.
- Demonstrates chaining template + model in LangChain's operator-based syntax.

Use-case
- Research assistant web app for non-technical users to summarize papers by criteria.


### `messages.py`

- Demonstrates direct use of `SystemMessage`, `HumanMessage`, `AIMessage`.
- Sends one request for `"Tell me about langchain"` to model; appends model reply into message list.

Concept
- Core LangChain message protocols for conversational state in memory.
- Shows how role messages are constructed and returned.

Use-case
- Simple debugging and verification of role-handling semantics.


### `message_placeholder.py`

- `ChatPromptTemplate` with `MessagesPlaceholder(variable_name='chat_history')`.
- Loads `chat_history.txt` from disk and injects into template context.
- Generates prompt with conversation history + new user query.

Concept
- Role placeholders allow including previously built chat messages in new prompts.
- Avoids manual concatenation and preserves message typed role structure.

Use-case
- Helpdesk assistant where an ongoing support conversation is reused for follow-up queries.


## ⚙️ Dependencies

- Python 3.10+ (recommended)
- `langchain_core`
- `langchain_groq`
- `streamlit` (for `prompt_ui.py`)
- `python-dotenv`

Install with:

```bash
pip install langchain-core langchain-groq streamlit python-dotenv
```


## ▶️ Run

- CLI chatbot: `python chatbot.py`
- Prompt template demo: `python prompt_template.py`
- Template generator/script: `python prompt_generator.py`
- Messages demo: `python messages.py`
- Placeholder demo: `python message_placeholder.py`
- UI web app: `streamlit run prompt_ui.py`


## 💡 Theoretical concepts covered

- Prompt engineering: controlling LLM output via templates and instructions.
- Role-based chat context: separation into `system`, `human`, `ai`.
- Stateful history and context retention for meaningful multi-turn conversations.
- Prompt guardrails & hallucination mitigation using explicit fallback text.
- UI + user input mapping to prompt fields for no-code/low-code usage.


## 🧩 Extension ideas

- Add persistence to `chat_history.txt` (append each conversation turn).
- Add token counting + truncation of history for long-running chat sessions.
- Incorporate `langchain` memory modules and `LLMChain` abstractions.
- Add tests for prompt formatting and prompt outputs expected patterns.

---

This README now documents all the files in the folder with theoretical foundation and practical application context as requested.