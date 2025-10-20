import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

endpoint=os.environ["AZURE_OPENAI_ENDPOINT"]
deployment=os.environ["AZURE_OPENAI_RESPONSES_DEPLOYMENT_NAME"]
model_name=os.environ["AZURE_OPENAI_RESPONSES_MODEL_NAME"]
api_version=os.environ["AZURE_OPENAI_API_VERSION"]

subscription_key = os.environ.get("AZURE_OPENAI_API_KEY")
if not subscription_key:
    raise ValueError("AZURE_OPENAI_API_KEY environment variable is not set")

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant.",
        },
        {
            "role": "user",
            "content": "I am going to Paris, what should I see?",
        }
    ],
    max_tokens=4096,
    temperature=1.0,
    top_p=1.0,
    model=deployment
)

print(response.choices[0].message.content)