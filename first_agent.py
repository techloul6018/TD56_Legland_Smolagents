"""TD 5&6 - Step 6: first smolagents agent.

Usage:
    pip install "smolagents[toolkit]"
    export HF_TOKEN=your_token_here
    python first_agent.py
"""
from smolagents import CodeAgent, WebSearchTool, InferenceClientModel

# Initialize the model. By default, this will use Qwen/Qwen3-Next-80B-A3B-Thinking
# through Hugging Face Inference Providers (authenticated with HF_TOKEN).
model = InferenceClientModel()

# Create an agent with a web search tool
agent = CodeAgent(tools=[WebSearchTool()], model=model, stream_outputs=True)

# Run the agent with a sample question
answer = agent.run("What is the capital of France?")
print("\nFinal answer:", answer)
