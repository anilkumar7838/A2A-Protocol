import asyncio

class GreetingAgent():
    '''Greeting agent that returns a greeting'''
    async def invoke(self):
        return "Hi Everyone! Welcome to the world of AI Agents!"
    

# Create Agent Executor
from a2a.server.agent_execution import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue
from a2a.helpers import new_text_message

class GreetingAgentExecutor(AgentExecutor):
    def __init__(self):
        self.agent = GreetingAgent()

    async def execute(self, context: RequestContext,event_queue: EventQueue):
        # Invoke the agent to get the greeting
        greeting = await self.agent.invoke()
        # Create a new agent text message with the greeting
        await event_queue.enqueue_event(new_text_message(greeting))
    
    async def cancel(self, request_context: RequestContext, event_queue: EventQueue):
        # Handle cancellation if needed
        raise Exception("Cancellation not implemented for GreetingAgentExecutor")

async def main():
    agent = GreetingAgent()
    greeting = await agent.invoke()
    print(greeting)

if __name__ == "__main__":
    asyncio.run(main())