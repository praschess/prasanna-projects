import os
from strands import Agent, tool
from strands.models.anthropic import AnthropicModel

# ─────────────────────────────────────────────
# CONCEPT 1: Model Configuration
#
# Every agent needs a "brain" — this is the LLM.
# AnthropicModel wraps Claude and lets you configure:
#   - model_id: which Claude version to use
#   - max_tokens: max length of the response
# ─────────────────────────────────────────────
def get_model():
    return AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        model_id="claude-haiku-4-5-20251001",
        max_tokens=1024,
    )

# ─────────────────────────────────────────────
# CONCEPT 2: The @tool decorator
#
# A "tool" is a Python function that an Agent can CALL.
# When the router agent needs football help, it doesn't
# answer itself — it calls this tool like a function.
#
# The docstring is CRITICAL: the LLM reads it to decide
# WHEN and HOW to use this tool. Write it clearly!
# ─────────────────────────────────────────────
@tool
def football_expert(query: str) -> str:
    """
    Answer football (soccer) related questions including rules, players, history, and tournaments.

    Args:
        query: A football question from the user
    Returns:
        A detailed football answer
    """
    # ─────────────────────────────────────────
    # CONCEPT 3: Creating an Agent
    #
    # agent = Agent(model, system_prompt)
    #
    # The system_prompt is WHO this agent is.
    # It sets the agent's expertise, tone, and behavior.
    # This agent knows football. That's its whole world.
    # ─────────────────────────────────────────
    try:
        agent = Agent(
            model=get_model(),
            system_prompt=(
                "You are an expert football (soccer) analyst with deep knowledge of "
                "players, clubs, tournaments, history, tactics, and rules. "
                "Provide accurate and insightful answers."
            ),
        )
        # agent(query) sends the query to Claude and returns a response object.
        # We wrap in str() to get plain text.
        return str(agent(query))
    except Exception as e:
        return f"Football agent error: {str(e)}"
