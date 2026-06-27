import httpx
import asyncio
import uuid
from a2a.client import A2ACardResolver, ClientFactory, ClientConfig
from a2a.utils.constants import TransportProtocol
from a2a.types import Message, Part, Role, SendMessageRequest

BASE_URL = "http://localhost:8000/"
PUBLIC_AGENT_CARD_URL = "/.well-known/agent-card.json"

async def main():
    async with httpx.AsyncClient() as httpx_client:
        #Get Agent Card from the server
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=BASE_URL)
        agent_card = await resolver.get_agent_card()
        print("Agent Card: ", agent_card)

        #A2A Client
        supported = [TransportProtocol.JSONRPC]
        factory = ClientFactory(
            ClientConfig(httpx_client=httpx_client, supported_protocol_bindings=supported)
        )
        a2a_client = factory.create(agent_card)
        print("A2A Client created with supported protocols: ", supported)

        #Send Message to the agent using JSON-RPC
        message = Message(
            role=Role.ROLE_USER,
            message_id=str(uuid.uuid4()),
            parts=[Part(text="Hello, Greeting Agent!")],
        )
        request = SendMessageRequest(message=message)

        async for event in a2a_client.send_message(request):
            print("Received event: ", event)

if __name__ == "__main__":
    asyncio.run(main())