"""TD 5&6 - Step 6: first smolagents agent.

Usage:
    pip install "smolagents[toolkit]"
    export HF_TOKEN=your_token_here
    python first_agent.py
"""
from smolagents import CodeAgent, WebSearchTool, InferenceClientModel

# Initialize the model, served through Hugging Face Inference Providers (authenticated with HF_TOKEN).
# The PDF uses InferenceClientModel(), whose default model (Qwen/Qwen3-Next-80B-A3B-Thinking) is no longer
# served by any provider ("model_not_supported" error): choose a model explicitly.
# It is billed: without Inference Providers credits you get "402 Payment Required".
model = InferenceClientModel(model_id="openai/gpt-oss-120b")
# Free alternative on a machine with a GPU (e.g. Colab T4), the model runs locally:
# from smolagents import TransformersModel
# model = TransformersModel(model_id="Qwen/Qwen3-4B-Instruct-2507", device_map="auto", torch_dtype="float16")

# Create an agent with a web search tool
agent = CodeAgent(tools=[WebSearchTool()], model=model, stream_outputs=True)

# Run the agent with a sample question
answer = agent.run("What is the capital of France?")
print("\nFinal answer:", answer)
