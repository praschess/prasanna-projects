import os
import pdfplumber
from strands import Agent, tool
from strands.models.anthropic import AnthropicModel

PDF_PATH = os.path.join(os.path.dirname(__file__), "..", "knowledge", "cricket.pdf")

# ─────────────────────────────────────────────
# CONCEPT 4: Knowledge Injection
#
# LLMs have a training cutoff and limited domain depth.
# You can give an agent EXTRA knowledge by injecting
# text directly into its system_prompt.
#
# This is called RAG (Retrieval-Augmented Generation)
# in its simplest form: fetch text → paste into prompt.
#
# Here we load a PDF and inject its text so the agent
# can answer questions about that specific content.
# ─────────────────────────────────────────────
def load_cricket_knowledge() -> str:
    if not os.path.exists(PDF_PATH):
        return "No cricket PDF found. Please drop cricket.pdf into the knowledge/ folder."
    with pdfplumber.open(PDF_PATH) as pdf:
        pages = [page.extract_text() or "" for page in pdf.pages]
    return "\n\n".join(pages)

def get_model():
    return AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        model_id="claude-haiku-4-5-20251001",
        max_tokens=1024,
    )

@tool
def cricket_expert(query: str) -> str:
    """
    Answer cricket-related questions using the cricket knowledge base PDF.

    Args:
        query: A cricket question from the user
    Returns:
        A detailed answer based on the cricket knowledge base
    """
    try:
        # Load the PDF text once per call
        knowledge = load_cricket_knowledge()

        # ─────────────────────────────────────────
        # The knowledge is injected into the system_prompt.
        # The agent now "knows" everything in that PDF.
        #
        # Limitation: if the PDF is huge, it eats up tokens.
        # Real-world systems use vector databases to search
        # only the relevant chunks — that's full RAG.
        # But for learning, this flat injection works great.
        # ─────────────────────────────────────────
        agent = Agent(
            model=get_model(),
            system_prompt=(
                "You are an expert cricket analyst. Use the following knowledge base to answer questions. "
                "If the answer is not in the knowledge base, say so clearly.\n\n"
                f"KNOWLEDGE BASE:\n{knowledge}"
            ),
        )
        return str(agent(query))
    except Exception as e:
        return f"Cricket agent error: {str(e)}"
