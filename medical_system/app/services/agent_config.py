from agents import ModelSettings, OpenAIChatCompletionsModel, RunConfig
from openai import AsyncOpenAI
from app.config import load_environment

# Load environment variables
env = load_environment()

# Provider – Gemini via OpenAI-compatible endpoint
provider = AsyncOpenAI(
    api_key="AIzaSyBcB3CcCn9qZR6Z3cSZZB6Jr-sCbEIiF9g",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Model wrapper
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",  # or gemini-2.0-flash if you want faster
    openai_client=provider,
)

# Model settings
model_settings = ModelSettings(
    temperature=0.3,
    top_p=0.8,
)

# Run configuration
run_config = RunConfig(
    model_provider=provider,
    tracing_disabled=True,
)
