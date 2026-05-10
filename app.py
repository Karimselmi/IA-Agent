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
        return "❌ Aucun fichier sélectionné."
    result = load_pdf(file.name)
    return result

with gr.Blocks(title="Expert Agent in Cybersecurity") as demo:

    gr.Markdown("# 🔐 Expert Agent in Cybersecurity")
    gr.Markdown(
        "Agent IA autonome spécialisé en **Pentesting**, **CVE**, **CTF**, "
        "**OSINT**, **Cryptographie**, **Forensics** et **Reverse Engineering**. "
        "Recherche temps réel · Analyse de rapports PDF · Exécution de scripts Python."
    )

    with gr.Row():
        with gr.Column(scale=3):
            gr.ChatInterface(
                fn=chat,
                chatbot=gr.Chatbot(
                    height=500,
                    placeholder="Pose ta question en cybersécurité...",
                    show_label=False,
                ),
                textbox=gr.Textbox(
                    placeholder="Ex: Cherche les dernières CVE critiques Apache 2024...",
                    container=False,
                    scale=7,
                ),
                examples=[
                    # From CDC section 2.3 use cases
                    "Cherche les dernières CVE critiques de 2024 pour Apache",
                    "Explique comment fonctionne une attaque XSS et donne un payload de test",
                    "Écris un script Python pour encoder 'admin:password' en Base64 et MD5",
                    "Quelles sont les étapes d'un pentest selon la méthodologie PTES ?",
                    "Cherche des writeups CTF sur des challenges de buffer overflow (Pwn)",
                    "Explique le Reverse Engineering d'un binaire ELF Linux",
                ],
                submit_btn="Envoyer",
            )

        with gr.Column(scale=1):
            gr.Markdown("### 📄 Upload un document")
            gr.Markdown(
                "Rapports de pentest, writeups CTF, "
                "documentation technique, bulletins CVE..."
            )
            pdf_input = gr.File(
                label="PDF",
                file_types=[".pdf"]
            )
            upload_btn = gr.Button("📥 Charger dans l'agent", variant="primary")
            upload_status = gr.Textbox(
                label="Statut",
                interactive=False,
                placeholder="Aucun document chargé..."
            )
            upload_btn.click(
                fn=upload_pdf,
                inputs=pdf_input,
                outputs=upload_status
            )

            gr.Markdown("---")
            gr.Markdown("### 🛠️ Outils disponibles")
            gr.Markdown("""
- 🌐 **Web Search** — CVEs, exploits, outils (Tavily)
- 📄 **Analyse PDF** — RAG hybride FAISS + BM25
- 🐍 **Code Python** — encodage, hash, scripts
- 🧠 **Mémoire** — cible, scope, contexte session
            """)

            gr.Markdown("---")
            gr.Markdown("### ⚠️ Usage éthique")
            gr.Markdown(
                "<small>Cet agent est conçu pour un usage "
                "**éducatif uniquement**. "
                "Toute technique offensive doit être appliquée "
                "sur des systèmes **autorisés**.</small>"
            )

demo.launch(
    theme=gr.themes.Soft(),
    show_error=True
)