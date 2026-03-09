import os
from strands import Agent, tool
from strands.models.anthropic import AnthropicModel

# ─────────────────────────────────────────────
# EXERCISE: Adding a new sport
#
# To add a new expert to this system you need exactly 3 things:
#   1. A get_model() function (copy-paste, just configure tokens)
#   2. A @tool-decorated function with a clear docstring
#   3. Register it in router.py's tools list
#
# That's it. The router automatically knows how to use it
# because the LLM reads the docstring to understand the tool.
# ─────────────────────────────────────────────

def get_model():
    return AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        model_id="claude-haiku-4-5-20251001",
        max_tokens=1024,
    )

@tool
def basketball_expert(query: str) -> str:
    """
    Answer basketball-related questions including NBA, FIBA, players, teams, history, rules, and tactics.

    Args:
        query: A basketball question from the user
    Returns:
        A detailed basketball answer
    """
    try:
        agent = Agent(
            model=get_model(),
            system_prompt=(
                "You are an expert basketball analyst with deep knowledge of the NBA, FIBA, "
                "college basketball, players, teams, history, tactics, and rules. "
                "Provide accurate and insightful answers for fans of all knowledge levels."
            ),
        )
        return str(agent(query))
    except Exception as e:
        return f"Basketball agent error: {str(e)}"
