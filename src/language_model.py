from ollama import ChatResponse, chat

from src.data_models import Role


class LargeLanguageModel:
    allowed_models = [
        "gemma4:latest",
        "gpt-oss:latest",
        "gemma3:latest",
        "llama3.1:latest",
    ]

    def __init__(self, model: str):
        self.model = self._set_model(model)

    def _set_model(self, model) -> str:
        if model.lower().strip() in self.allowed_models:
            return model
        else:
            raise ValueError(
                f"Choose from allowed models. Allowed models are: {self.allowed_models}"
            )

    def get_response(self, content: str) -> ChatResponse:
        response: ChatResponse = chat(
            model=self.model, messages=[{"role": Role.USER, "content": content}]
        )
        return response
