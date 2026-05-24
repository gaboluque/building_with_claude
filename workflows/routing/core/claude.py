from anthropic import Anthropic
from anthropic.types import Message


class Claude:
    def __init__(self, model: str):
        self.client = Anthropic()
        self.model = model

    def add_user_message(self, messages: list, message):
        messages.append(
            {
                "role": "user",
                "content": message.content
                if isinstance(message, Message)
                else message,
            }
        )

    def add_assistant_message(self, messages: list, message):
        messages.append(
            {
                "role": "assistant",
                "content": message.content
                if isinstance(message, Message)
                else message,
            }
        )

    def text_from_message(self, message: Message) -> str:
        return "\n".join(
            [block.text for block in message.content if block.type == "text"]
        )

    def chat(
        self,
        messages,
        model: str | None = None,
        system=None,
        temperature: float = 1.0,
        stop_sequences: list[str] | None = None,
        tools=None,
        tool_choice=None,
        max_tokens: int = 4000,
    ) -> Message:
        params = {
            "model": model or self.model,
            "max_tokens": max_tokens,
            "messages": messages,
            "temperature": temperature,
        }

        if stop_sequences:
            params["stop_sequences"] = stop_sequences

        if tools:
            params["tools"] = tools

        if tool_choice:
            params["tool_choice"] = tool_choice

        if system:
            params["system"] = system

        return self.client.messages.create(**params)
