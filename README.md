# WAR ROOM

WAR ROOM is a real-time multi-agent crisis command center. One decision-maker speaks to a room of specialist AI advisors, and the system turns live voice input into coordinated analysis, disagreement, escalation handling, and decision support.

This repo is being positioned for the **AI Agent Olympics Hackathon** with a **Speechmatics-first** story:

- `Speechmatics + LiveKit` for real-time speech-to-text, turn detection, and voice output
- `OpenAI` for reasoning, scenario generation, and structured drafting
- `Multi-agent orchestration` for collaborative enterprise decision support

## Winning Story

Hackathons are not won by “we used an API.” They are won by showing a clear problem, a differentiated product, strong technical execution, and a demo people remember.

WAR ROOM is optimized around those signals:

- **Application of Technology:** Speechmatics is used in the core interaction loop, not as a decorative add-on. Voice is the interface.
- **Business Value:** The product targets enterprise crisis response, a real budget-owning workflow where speed, coordination, and clarity matter.
- **Originality:** This is not a chatbot. It is a live command center with multiple specialist agents, shared state, conflict handling, and escalation logic.
- **Presentation:** The architecture is legible, the demo path is strong, and the repo now tells one coherent submission story.

## What It Does

The user acts as the Chairman. They can speak or type a crisis brief, then manage a team of AI specialists such as legal, communications, engineering, and operations.

The system:

- Generates a scenario and assembles the right specialist agents
- Routes live chairman input into the reasoning loop
- Maintains a shared crisis board and isolated agent memory
- Streams voice, transcripts, and live state updates to the frontend
- Simulates pressure through escalations, conflicts, and timed developments
- Produces board-style outputs instead of generic chat replies

## Why Speechmatics Matters

Speechmatics is part of the product’s core value, not just the stack list.

- **Real-time transcription:** lets the command center respond immediately to spoken input
- **Smart turn detection:** makes the interaction feel operational rather than push-to-talk robotic
- **Voice-first workflow:** supports a live control-room experience instead of a text-only dashboard
- **Hackathon fit:** the product directly matches the Speechmatics challenge around conversational AI, voice-powered copilots, and multi-speaker enterprise workflows

## Product Thesis

In high-stakes situations, one general-purpose assistant is not enough. Decision-makers need a room:

- one agent protecting legal exposure
- one agent protecting public trust
- one agent protecting operations
- one agent surfacing second-order risk

WAR ROOM creates that room, keeps those viewpoints distinct, and turns voice into coordinated action.

## Architecture

### System Shape

```mermaid
graph TD
    UI[Next.js Frontend] <-->|REST + WebSockets| API[FastAPI Backend]
    API <-->|State + Commands| ORCH[Session Orchestrator]
    ORCH --> SA[Scenario Analyst]
    ORCH --> AG[Specialist Agents]
    ORCH --> OA[Observer Agent]
    ORCH --> WA[World Agent]
    UI <-->|WebRTC / LiveKit| VW[Speechmatics Voice Worker]
    VW <-->|STT / TTS| SM[Speechmatics]
    AG <-->|Reasoning| LLM[OpenAI]
    OA --> DB[(Firestore / Local Store)]
    AG --> DB
    WA --> DB
```

### Runtime Responsibilities

- **Frontend:** renders the war room UI, audio state, agent roster, crisis board, and feed
- **FastAPI backend:** owns sessions, orchestration, routing, state, and agent lifecycle
- **Speechmatics LiveKit worker:** handles the voice runtime path for real-time STT/TTS
- **OpenAI layer:** powers scenario creation, agent reasoning, and document drafting
- **State store:** keeps shared crisis state and isolated per-agent memory

### Voice Path

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant V as LiveKit Voice Worker
    participant S as Speechmatics
    participant B as Backend
    participant A as Agents

    U->>F: Speak crisis update
    F->>V: Stream audio
    V->>S: Realtime STT
    S-->>V: Transcript + turn signals
    V-->>B: Chairman input
    B->>A: Route to specialist agents
    A->>B: Structured replies and state updates
    B-->>F: Feed + board + roster updates
    V->>S: TTS generation
    S-->>V: Agent voice audio
    V-->>F: Spoken response
```

## Agent Model

WAR ROOM is intentionally multi-agent.

- **Scenario Analyst:** designs the crisis, cast, tensions, and opening conditions
- **Specialist Agents:** argue from distinct professional incentives and blind spots
- **Observer Agent:** scores trust, contradiction, and alignment
- **World Agent:** injects escalation events and external pressure

This is what makes the system more than a voice shell around one LLM.

## Hackathon Positioning

WAR ROOM fits multiple judging lenses at once:

- **Speechmatics track:** real-time voice-first agent workflow
- **Enterprise utility:** boardroom and crisis-response use case
- **Collaborative systems:** multiple specialized agents coordinating toward a shared goal
- **Multimodal intelligence:** voice input, live transcripts, structured outputs, and dashboard state

## Tech Stack

- `Next.js 15` frontend
- `FastAPI` backend
- `Speechmatics` voice I/O
- `LiveKit Agents` voice transport/runtime
- `OpenAI` reasoning models
- `Firestore` or local storage for state
- `WebSockets` for live UI sync

## Repo Map

- `src/` — frontend application
- `backend/main.py` — FastAPI entrypoint
- `backend/agents/` — scenario, specialist, observer, and world agents
- `backend/gateway/` — REST and WebSocket routes
- `backend/voice/speechmatics_livekit_worker.py` — Speechmatics voice worker entrypoint
- `backend/docs/SETUP_KEYS.md` — setup and credential guide

## Local Run

### 1. Frontend

```bash
npm install
npm run dev
```

### 2. Backend API

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

### 3. Speechmatics Voice Worker

```bash
cd backend
source .venv/bin/activate
python voice/speechmatics_livekit_worker.py dev
```

### 4. Required Environment

See `backend/.env.example` and `backend/docs/SETUP_KEYS.md`.

Required keys:

- `OPENAI_API_KEY`
- `SPEECHMATICS_API_KEY`
- `LIVEKIT_URL`
- `LIVEKIT_API_KEY`
- `LIVEKIT_API_SECRET`

## Demo Flow

For the strongest hackathon demo, show this sequence:

1. Start with a clean war room.
2. Speak a crisis scenario out loud.
3. Let the system assemble the specialist team.
4. Show live transcript + immediate agent response.
5. Force disagreement between legal, comms, and operations.
6. Trigger an escalation event.
7. Show the crisis board update in real time.
8. End with a clear executive decision or response package.

That tells a stronger story than “here is a dashboard.”

## What Makes This Competitive

- The user experience is memorable because it is voice-first and multi-agent.
- The system has a strong enterprise narrative, not just technical novelty.
- Speechmatics is used in the core control loop, which matters for sponsor judging.
- The architecture is explainable enough for judges and technical enough for engineers.

## Status

The repo is currently organized to present a coherent `Speechmatics + LiveKit + OpenAI` submission story across config, docs, architecture, and runtime entrypoints.
