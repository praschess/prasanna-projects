# Sports Agent — Learning Roadmap

## ✅ Completed
- [x] Basic agent setup (`AnthropicModel` + `Agent`)
- [x] `@tool` decorator pattern
- [x] Router → Specialist pattern (orchestrator/worker)
- [x] Streamlit UI with chat history

## 🔄 In Progress
_Nothing active yet_

## 📋 Backlog

### Concept: Conversation Memory
- [ ] Give specialist agents conversation history (multi-turn within a session)
- [ ] Persist memory across sessions using Strands memory tools

### Concept: Streaming Responses
- [ ] Stream tokens from specialist agents to the UI in real time
- [ ] Show typing indicator / live output in Streamlit

### Concept: External Tools
- [ ] Add web search tool to a specialist (e.g., live scores, recent news)
- [ ] Add a stats API tool (e.g., fetch real player/match data)

### Concept: Parallel Agent Execution
- [ ] Fan out a query to multiple specialists simultaneously
- [ ] Aggregate and synthesize responses (e.g., "compare Messi and Federer")

### Concept: Human-in-the-Loop
- [ ] Add an approval step before agent takes an action
- [ ] Demonstrate interrupt/resume pattern

### Concept: Agent Chains
- [ ] Build a pipeline where one agent's output feeds into the next
- [ ] Example: Router → Analyst → Summarizer

### Concept: New Sport / Dynamic Routing
- [ ] Add a new sport without changing the router (test extensibility)
- [ ] Explore dynamic tool registration

## 🗒️ Notes
- Framework: Strands Agents
- Model: claude-opus-4-6
- UI: Streamlit
- Goal: Explore multi-agent patterns freely