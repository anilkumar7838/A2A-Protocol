**Project Overview**
- Simple A2A demo: a `Greeting Agent` server and a small client.

**Key files**
- `dummy_agent/__main__.py` — agent server entry (builds `AgentCard`, request handler, mounts routes on FastAPI).
- `dummy_agent/agent_executor.py` — agent executor logic (produces agent messages).
- `dummy_agent/client.py` — example client that resolves the agent card and sends a `SendMessageRequest`.
- `main.py` — simple placeholder script.

**Architecture & flow**
- Server builds an `AgentCard` including `supported_interfaces` (an `AgentInterface` describing transport and URL).
- Server mounts A2A routes onto a `FastAPI` app using `add_a2a_routes_to_fastapi(...)`:
  - agent card route: `/.well-known/agent-card.json` (this package uses `/.well-known/agent-card.json` by default)
  - JSON-RPC and REST endpoints for sending/receiving A2A messages
- Client resolves the agent card, selects a compatible transport from `supportedInterfaces`, builds a `SendMessageRequest(message=Message(...))`, then calls `client.send_message(request)` and iterates `StreamResponse` events.

**Quick setup (macOS)**

1. Create and activate a virtualenv (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install runtime deps (adjust versions as needed):

```bash
pip install fastapi uvicorn a2a-sdk httpx
```

3. Start the server (from project root):

```bash
# run the module directly (this file calls `uvicorn.run`)
python dummy_agent/__main__.py

# or run via uvicorn if you expose `app` directly:
# uvicorn dummy_agent.__main__:app --reload
```

4. Verify the agent card (should include `supportedInterfaces`):

```bash
curl -i http://127.0.0.1:8000/.well-known/agent-card.json
```

You should see a `supportedInterfaces` array with entries like:

```json
"supportedInterfaces":[{"url":"http://localhost:8000/","protocolBinding":"JSONRPC","protocolVersion":"1.0"}]
```

5. Run the example client (in the same venv):

```bash
python dummy_agent/client.py
```

The client will print the resolved agent card and then stream events returned by the server.

**Troubleshooting**
- `no compatible transports found.`: your `AgentCard` must include `supported_interfaces` describing at least one supported transport (e.g. JSON-RPC). We added an `AgentInterface` with `protocol_binding=TransportProtocol.JSONRPC` in `dummy_agent/__main__.py`.
- `.well-known/agent-card.json` returns old output: stop and restart the server so it loads the updated `AgentCard` object.
- Import errors (e.g. `new_agent_text_message`): the SDK exposes helpers in different modules depending on version — prefer `a2a.helpers.new_text_message`, `SendMessageRequest`, `Part(text=...)`, and `Role.ROLE_USER` for this project.

**What I changed while preparing this README**
- Ensured `dummy_agent/__main__.py` constructs `AgentCard` with `supported_interfaces` so clients can detect transports.
- Adjusted `dummy_agent/client.py` to use `TransportProtocol.JSONRPC`, `Role.ROLE_USER`, and send a `SendMessageRequest`.
- Fixed `dummy_agent/agent_executor.py` to use `a2a.helpers.new_text_message` (if needed in your copy).
- Added a `.gitignore` with typical Python and editor ignores.

 - **Next steps I can help with**
  - Add a `requirements.txt` or pin versions in `pyproject.toml`.
  - Add a small automated test that starts the server then runs the client.
  - Commit these changes and create a GitHub repo release.

If you want any of the next steps, tell me which one to do next and I’ll proceed.
