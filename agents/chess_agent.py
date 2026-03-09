import os
from strands import Agent, tool
from strands.models.anthropic import AnthropicModel

def get_model():
    return AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        model_id="claude-haiku-4-5-20251001",
        max_tokens=1024,
    )

# ─────────────────────────────────────────────
# CONCEPT 2 (continued): Tools as Agents
#
# Notice: this tool CREATES an agent internally.
# That's the key insight of multi-agent systems:
#
#   Tool = a function the parent agent can call
#   Agent = an LLM that can USE tools
#
# So an agent can BE a tool for another agent.
# This is how you build hierarchies:
#   Router Agent → calls chess_expert tool
#                → chess_expert tool creates its own Agent
#                → that Agent answers the question
#
# Each level of agent can have its own:
#   - Model (could even use a different LLM!)
#   - System prompt (different expertise)
#   - Tools (its own sub-tools!)
# ─────────────────────────────────────────────
@tool
def chess_expert(query: str) -> str:
    """
    Answer chess-related questions including openings, tactics, strategy, history, and famous games.

    Args:
        query: A chess question from the user
    Returns:
        A detailed chess answer
    """
    try:
        agent = Agent(
            model=get_model(),
            system_prompt=(
                "You are a grandmaster-level chess expert with deep knowledge of "
                "openings, tactics, endgames, strategy, chess history, and famous players. "
                "Explain concepts clearly for players of all levels."
            ),
        )
        return str(agent(query))
    except Exception as e:
        return f"Chess agent error: {str(e)}"
