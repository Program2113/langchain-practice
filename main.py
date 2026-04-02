def main():
    print("Hello from langchain-updated!")
from langchain.agents import create_agent
create_agent(
    model="gpt-4o-mini",
    tools = [],
    system_prompt="You're a helpful assistant."
)
from langchain_groq import gro

if __name__ == "__main__":
    main()
