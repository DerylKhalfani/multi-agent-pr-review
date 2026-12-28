import os
from dotenv import load_dotenv
from anthropic import Anthropic
from multi_agent_pr.config import explainer_model, reviewer_model

load_dotenv()

anthropic_api_key = os.environ.get("ANTHROPIC_API_KEY")


def call_model(prompt: str, model_choice: str) -> str:
    client = Anthropic(
        api_key=anthropic_api_key
    )

    model_output = ""

    message = client.messages.create(
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": model_choice,
            }
        ],
        model=explainer_model
    )

    for text_block in message.content:
        model_output += text_block.text + "\n"

    return model_output


if __name__ == "__main__":
    model_output = call_model("hello claude")

    print(model_output)