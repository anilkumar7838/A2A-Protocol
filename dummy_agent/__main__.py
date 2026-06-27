from a2a.types import AgentCard, AgentSkill, AgentCapabilities, AgentInterface
from a2a.utils.constants import TransportProtocol
from agent_executor import GreetingAgentExecutor
import uvicorn

def main():

    greeting_skill = AgentSkill(
        id="123",
        name="Greeting Skill",
        description="A skill that returns a greeting",
        tags=["greeting","hello","welcome"],
        examples=["Hello", "Hi", "Welcome","Hey"],
    )

    agent_card = AgentCard(
        name="Greeting Agent",
        description="An agent that returns a greeting",
        documentation_url="http://localhost:8000/",
        supported_interfaces=[
            AgentInterface(
                url="http://localhost:8000/",
                protocol_binding=TransportProtocol.JSONRPC,
                protocol_version="1.0",
            )
        ],
        default_input_modes=["text"],
        default_output_modes=["text"],
        skills=[greeting_skill],
        version="1.0.0",
        capabilities=AgentCapabilities()
        )
    
    # requestHandler
    from a2a.server.request_handlers import DefaultRequestHandler
    from a2a.server.tasks import InMemoryTaskStore
    from fastapi import FastAPI
    from a2a.server.routes import (
        add_a2a_routes_to_fastapi,
        create_agent_card_routes,
        create_jsonrpc_routes,
        create_rest_routes,
    )

    request_handler = DefaultRequestHandler(
        agent_executor=GreetingAgentExecutor(),
        task_store=InMemoryTaskStore(),
        agent_card=agent_card,
    )

    app = FastAPI()
    add_a2a_routes_to_fastapi(
        app,
        agent_card_routes=create_agent_card_routes(agent_card),
        jsonrpc_routes=create_jsonrpc_routes(request_handler, rpc_url='/'),
        rest_routes=create_rest_routes(request_handler),
    )

    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()