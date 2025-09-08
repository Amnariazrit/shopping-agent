from agents import Agent, Runner
from connection import config

shopping_agent = Agent(
    name="Shopping Agent",
    instructions ="""You are a shopping agent. you can help users find products and making purchases.""",
    handoff_description = "A shopping agent to help users find products and making purchases."
)

support_agent = Agent(
    name = "Support Agent",
    instructions= """You assist users with all matters related to returns, refunds, and payments.""",
    handoff_description = "A support agent to help users in matters after they have made a purchase."
)

triage_agent = Agent(
    name="Triage Agent",
    instructions ="""You are a triage agent, you delegate tasks to specialized agents based on user requests, 
    when user ask shopping related question, you always use given tools, you 
    never answer on your own, Always use given tools to answer user queries.""",

    tools = [shopping_agent.as_tool(
        tool_name="transfer_to_shopping_agent", 
        tool_description="you help users find products and making purchases."
    ),
    support_agent.as_tool(
        tool_name="transfer_to_support_agent",
        tool_description="you help users with post purchases issues like returns, refunds, and payments.")
        ],
    
    )

result = Runner.run_sync(
    triage_agent,
    input = "I want to buy a new phone",
    run_config = config,
    max_turns= 2

)

print(result.final_output)
