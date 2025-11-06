import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Create an AIProjectClient from an endpoint, copied from your Azure AI Foundry project.
# You need to login to Azure subscription via Azure CLI and set the environment variables
project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]  # Ensure the PROJECT_ENDPOINT environment variable is set

# project connection string (alternative to endpoint)
project_connection_string = os.environ.get("FOUNDRY_PROJECT_CONNECTION_STRING")

# project agent id
project_agent_id = os.environ["FOUNDRY_PROJECT_AGENT_ID"]

# Create an AIProjectClient instance
project_client = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),  # Use Azure Default Credential for authentication
)

with project_client:
    agents_client = project_client.agents

    # Iterate and list the names and id of each agent in the project
    for agent in agents_client.list_agents():
        print(f"Agent Name: {agent.name}, Agent ID: {agent.id}")

    agent = project_client.agents.get_agent(project_agent_id)

    thread = project_client.agents.threads.create()
    print(f"Created thread, ID: {thread.id}")

    message = project_client.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content="Hi Agent! How are you doing today?"
    )

    run = project_client.agents.runs.create_and_process(
        thread_id=thread.id,
        agent_id=agent.id)

    if run.status == "failed":
        print(f"Run failed: {run.last_error}")
    else:
        messages = project_client.agents.messages.list(thread_id=thread.id, limit=10)

        for message in messages:
            if message.text_messages:
                print(f"{message.role}: {message.text_messages[-1].text.value}")

