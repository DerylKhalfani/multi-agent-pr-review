import os
from dotenv import load_dotenv
from anthropic import Anthropic
from multi_agent_pr.config import explainer_model, reviewer_model

load_dotenv()

anthropic_api_key = os.environ.get("ANTHROPIC_API_KEY")


def call_model(prompt: str,  instruction_prompt: str, model_choice: str = "claude-haiku-5-5") -> str:
    client = Anthropic(
        api_key=anthropic_api_key
    )

    model_output = ""

    message = client.messages.create(
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model=model_choice,
        system=instruction_prompt
    )

    for text_block in message.content:

        if text_block.type == "text":
            model_output += text_block.text + "\n"
        else:
            continue

    return model_output


if __name__ == "__main__":
    model_output = call_model("hello claude", "I want you to reply in bahasa indonesia", reviewer_model)

    print(model_output)