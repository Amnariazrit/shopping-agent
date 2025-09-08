from agents import Agent, Runner, trace, function_tool
from connection import config
import requests
import rich
import asyncio
from dotenv import load_dotenv

load_dotenv()

# Get products from API by using function tool
@function_tool
def get_products():
    """Fetch a list of products from the API."""
    url = "https://template6-six.vercel.app/api/products"
    try:
        response = requests.get(url)
        response.raise_for_status()
        products = response.json()
        return products
    except requests.RequestException as e:
        return {"error": str(e)}
      
print("\nWelcome to the Shopping Agent! \n")
user_input = input("Enter your shopping query: ")

agent = Agent(
    name="Shopping Agent",
    instructions="""You are a helpful shopping assistant. Use the product list
    from the API to recommend products based on user queries.""",
    tools=[get_products]
    ) 
    
async def main():
    with trace("shopping_agent"):
        Result = await Runner.run(
            agent,
            user_input,
            run_config=config,
        )

        rich.print(f"[yellow] Agent Response:[/yellow] {Result.final_output}")
        print("\nThank you for using the Shopping Agent!")
        print("I hope you found what you were looking for.")
        print("Goodbye!")
               
if __name__ == "__main__":
    asyncio.run(main())    

  
    
