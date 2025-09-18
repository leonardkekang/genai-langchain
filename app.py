import os

from langchain_openai import AzureChatOpenAI

# Load environment
OPENAI_API_HOST = os.getenv("OPENAI_API_HOST")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_VERSION = os.getenv("OPENAI_API_VERSION")

# Initialize LLM wrapper for Azure OpenAI Chat Model
llm = AzureChatOpenAI(
    azure_deployment="gpt-4o-mini",
    temperature=0.5,
    api_version=OPENAI_API_VERSION,
    api_key=OPENAI_API_KEY,
    azure_endpoint=OPENAI_API_HOST
)

message = "Write me a poem"
query = llm.invoke(message)

print(f"\nMessage: {message}")
print(f"\nResponse: \n{query.content}")
