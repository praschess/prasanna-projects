import os
from strands import Agent
from strands.models.anthropic import AnthropicModel
from strands.hooks import BeforeToolCallEvent, AfterToolCallEvent
from agents.cricket_agent import cricket_expert
from agents.football_agent import football_expert
from agents.chess_agent import chess_expert
from agents.basketball_agent import basketball_expert

# ─────────────────────────────────────────────
# CONCEPT 4: Hooks
#
# Hooks let you intercept agent lifecycle events.
# BeforeToolCallEvent fires just before a tool runs.
# AfterToolCallEvent fires just after it completes.
#
# We use this to build a real-time trace of what
# the agent is doing — which expert was picked,
# what query was sent, what came back.
# ─────────────────────────────────────────────

# Module-level trace log — app.py reads and clears this per request
trace_log: list[dict] = []


def _before_tool(event: BeforeToolCallEvent) -> None:
    trace_log.append({
        "event": "tool_called",
        "tool": event.tool_use["name"],
        "input": event.tool_use.get("input", {}),
    })


def _after_tool(event: AfterToolCallEvent) -> None:
    trace_log.append({
        "event": "tool_result",
        "tool": event.tool_use["name"],
        "status": event.result.get("status", "unknown"),
    })

# ─────────────────────────────────────────────
# CONCEPT 3: The Router Pattern
#
# A Router is an agent whose ONLY job is to read
# the user's message and delegate to the right expert.
#
# It has NO domain knowledge itself. It just routes.
#
# This is a fundamental multi-agent pattern called:
#   "Orchestrator → Worker" or "Router → Specialist"
#
# Why is this powerful?
#   - Each expert can be tuned independently
#   - You can add new sports without changing others
#   - The router stays simple; specialists stay focused
# ─────────────────────────────────────────────

def get_model():
    return AnthropicModel(
        client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
        model_id="claude-haiku-4-5-20251001",
        max_tokens=2048,
    )

def create_router() -> Agent:
    # ─────────────────────────────────────────
    # KEY IDEA: tools=[cricket_expert, football_expert, chess_expert]
    #
    # By passing tools to the Agent, we give it the ABILITY
    # to call those functions. The Agent (Claude) will:
    #   1. Read the user message
    #   2. Decide which tool matches
    #   3. Call that tool with the user's query
    #   4. Return the tool's response to the user
    #
    # The LLM reads each tool's docstring to understand
    # what it does. That's how it picks the right one.
    # ─────────────────────────────────────────
    agent = Agent(
        model=get_model(),
        system_prompt=(
            "You are a sports routing assistant. Your job is to understand what sport "
            "the user is asking about and route to the right expert:\n\n"
            "- Use 'cricket_expert' for any cricket questions (rules, players, matches, IPL, World Cup, etc.)\n"
            "- Use 'football_expert' for any football/soccer questions (FIFA, Premier League, players, tactics, etc.)\n"
            "- Use 'chess_expert' for any chess questions (openings, tactics, players, tournaments, etc.)\n"
            "- Use 'basketball_expert' for any basketball questions (NBA, FIBA, players, teams, tactics, etc.)\n\n"
            "Always delegate to the appropriate expert tool. Do not answer directly yourself."
        ),
        tools=[cricket_expert, football_expert, chess_expert, basketball_expert],
        #       ↑ Each of these is a @tool-decorated function
        #         The Agent will call whichever one fits the question
    )
    agent.add_hook(_before_tool)
    agent.add_hook(_after_tool)
    return agent
