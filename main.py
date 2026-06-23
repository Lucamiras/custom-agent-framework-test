from src.agent import Agent
from src.language_model import LargeLanguageModel
from src.tools import add_two_numbers


def main():
    llm = LargeLanguageModel("gemma4:latest")
    agent = Agent(llm=llm, name="Tony", tools=[add_two_numbers])

    prompt = "What is 999 + 999?"
    print("USER:", prompt)

    response = agent.invoke(prompt)
    if response:
        print("ASSISTANT:", response.response_text)


if __name__ == "__main__":
    main()
