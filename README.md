# TD 5&6 – Building AI agents with Hugging Face smolagents

| File | Content | Colab |
|---|---|---|
| `TD56_smolagents.ipynb` | Part 1: setup, first agent, web-search agent, multi-agent system (manager + web-search worker), custom `@tool`, when to use / avoid agents. Part 2: checklist for the Hugging Face Agents Course (Unit 1 certificate). | [Open](https://colab.research.google.com/github/techloul6018/TD56_Legland_Smolagents/blob/main/TD56_smolagents.ipynb) |
| `first_agent.py` | Step 6 of the instructions, as a script: `python first_agent.py` | – |
| `GUIDE.md` | Step-by-step guide (in French): token, Colab secrets, expected outputs, credits, troubleshooting, certificate | – |
| `socialMediaAgent_colab.ipynb` | Optional part: corrected social media agent (runs on Colab, posting off by default) | [Open](https://colab.research.google.com/github/techloul6018/TD56_Legland_Smolagents/blob/main/socialMediaAgent_colab.ipynb) |
| `socialMediaAgent.ipynb` | Original notebook of the optional part (does not run as is: see the corrected version) | – |

**Before running:** select a **T4 GPU** runtime (*Runtime → Change runtime type*) and add a Hugging Face token as a Colab secret named `HF_TOKEN` (🔑 panel, enable notebook access).
By default (`BACKEND = "local"`) the model runs for free on Colab's GPU. `BACKEND = "hf"` uses Hugging Face Inference Providers, which need paid credits (otherwise error 402).
