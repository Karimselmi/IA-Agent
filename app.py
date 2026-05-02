from dotenv import load_dotenv
load_dotenv()

import gradio as gr
from agent.core import run_agent
from agent.tools.pdf_rag import load_pdf

def chat(message, history):
    if not message.strip():
        return ""
    return run_agent(message, history)

def upload_pdf(file):
    if file is None:
        return "❌ No file selected."
    result = load_pdf(file.name)
    return result

with gr.Blocks(title="Research Assistant Agent") as demo:

    # Header
    gr.Markdown("# 🔬 Research Assistant Agent")
    gr.Markdown(
        "An intelligent agent that can **search the web**, **analyze PDFs**, "
        "**execute Python code**, and **remember information** across your session."
    )

    with gr.Row():
        # Left — main chat (scale 3 = wider)
        with gr.Column(scale=3):
            gr.ChatInterface(
                fn=chat,
                chatbot=gr.Chatbot(
                    height=500,
                    placeholder="Ask me anything — I'll search, analyze, or calculate for you.",
                    show_label=False,
                ),
                textbox=gr.Textbox(
                    placeholder="Type your question here...",
                    container=False,
                    scale=7,
                ),
                examples=[
                    "What is RAG and how does it work?",
                    "Search for the latest research on LLM hallucination in 2024",
                    "Calculate the perplexity if cross-entropy loss is 2.3",
                    "What does the uploaded PDF talk about?",
                    "Search for what BLEU score is, then calculate it for: reference='the cat sat on the mat', hypothesis='the cat is on the mat'",
                ],
                submit_btn="Send",
            )

        # Right — PDF upload panel
        with gr.Column(scale=1):
            gr.Markdown("### 📄 Upload a PDF")
            gr.Markdown("Upload any research paper or document. The agent will be able to answer questions about its content.")
            pdf_input = gr.File(
                label="Research Paper",
                file_types=[".pdf"]
            )
            upload_btn = gr.Button("📥 Load into agent", variant="primary")
            upload_status = gr.Textbox(
                label="Status",
                interactive=False,
                placeholder="No document loaded yet..."
            )
            upload_btn.click(
                fn=upload_pdf,
                inputs=pdf_input,
                outputs=upload_status
            )

            gr.Markdown("---")
            gr.Markdown("### 🛠️ Available Tools")
            gr.Markdown("""
- 🌐 **Web search** — Tavily real-time search
- 📄 **PDF analysis** — Hybrid RAG (FAISS + BM25)
- 🐍 **Code executor** — Python sandbox
- 🧠 **Memory** — Session key-value store
            """)

demo.launch(
    theme=gr.themes.Soft(),
    show_error=True
)