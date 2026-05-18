# How to Configure API Keys for WAR ROOM

This guide explains how to obtain and configure the necessary API keys and credentials required to run the **WAR ROOM** backend environment based on the `.env.example`.

---

## 1. Google Cloud Platform (GCP) & Firestore

GCP is utilized for Firestore (database state) and optionally Pub/Sub (events).

### Local Development (Free Emulators)

For local development, real GCP credentials are not required. You can utilize the local Google Cloud emulators.

1. Install the Google Cloud CLI.
2. Run the emulator suite:

   ```bash
   gcloud components install cloud-firestore-emulator pubsub-emulator
   gcloud emulators firestore start --host-port=localhost:8080
   gcloud emulators pubsub start --host-port=localhost:8085
   ```

3. Ensure these emulator endpoints are set in your `.env`:

   ```env
   FIRESTORE_EMULATOR_HOST=localhost:8080
   PUBSUB_EMULATOR_HOST=localhost:8085
   PUBSUB_TOPIC=war-room-events
   ```

### Production Deployment

1. Create a [GCP Project](https://console.cloud.google.com/) and enable the **Firestore API** and **Pub/Sub API**.
2. Create an IAM Service Account with the required roles (e.g., `Cloud Datastore User`, `Pub/Sub Admin`).
3. Generate and download a JSON service account key.
4. Set the path in your `.env` (ensure emulators are commented out for production):

   ```env
   GCP_PROJECT_ID=your-gcp-project-id
   GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json
   ```

---

## 2. OpenAI API Key (Reasoning Models)

OpenAI powers the reasoning, scenario generation, and text-side agent orchestration for this hackathon submission.

### How to get it

1. Sign in to your OpenAI account and generate an API key.
2. Add the following to your `.env`:

   ```env
   OPENAI_API_KEY=your-openai-api-key
   OPENAI_BASE_URL=https://api.openai.com/v1

   # Recommended Default Models
   OPENAI_SCENARIO_MODEL=gpt-4o-mini
   OPENAI_AGENT_MODEL=gpt-4o-mini
   OPENAI_FAST_MODEL=gpt-4o-mini
   OPENAI_VISION_MODEL=gpt-4o-mini
   ```

---

## 3. Speechmatics API Key (for LiveKit voice I/O)

Speechmatics credentials are required for the AI agents' primary voice I/O, orchestrated by the LiveKit pipeline.

### How to get it

1. Sign in to your Speechmatics account and create an API key.
2. Add it to your `.env`:

   ```env
   SPEECHMATICS_API_KEY=your-speechmatics-api-key
   SPEECHMATICS_DEFAULT_VOICE=sarah
   SPEECHMATICS_LANGUAGE=en
   SPEECHMATICS_TURN_DETECTION_MODE=SMART_TURN
   ```

---

## 4. LiveKit (Real-time WebRTC Audio)

LiveKit is required for the backend-managed WebRTC voice transport ensuring latency-free interaction between the Chairman and the Agents.

### How to get it

1. Create a free account at [LiveKit Cloud](https://cloud.livekit.io/).
2. Provision a new project.
3. In the project dashboard under Settings/Keys, locate your **WebSocket URL**, **API Key**, and **API Secret**.
4. Add them to your `.env`:

   ```env
   LIVEKIT_URL=wss://your-project.livekit.cloud
   LIVEKIT_API_KEY=your-livekit-api-key
   LIVEKIT_API_SECRET=your-livekit-api-secret
   ```

### Speechmatics LiveKit worker

Run the dedicated voice worker when you want the Speechmatics voice path active:

```bash
python backend/voice/speechmatics_livekit_worker.py dev
```

For local terminal testing:

```bash
python backend/voice/speechmatics_livekit_worker.py console
```

---

## 5. General Application Settings

Finally, set up the standard FastAPI/application properties in your `.env`:

```env
# Network and Environment
HOST=0.0.0.0
PORT=8000
DEBUG=true
ENVIRONMENT=development  # Use "development" (local datastore) or "production" (Firebase)

# Voice and Agent Settings
VOICE_BACKEND=livekit_speechmatics
SINGLE_AGENT_VOICE_MODE=false
MAX_AGENTS_PER_SESSION=4
```
