from openai import OpenAI
from .chatgptapi_translator import ChatGPTAPI


OPENROUTER_MODEL_LIST = [
    "anthropic/claude-3.5-sonnet",
    "anthropic/claude-3-opus",
    "openai/gpt-4-turbo",
    "openai/gpt-4o",
    "google/gemini-pro-1.5",
    "meta-llama/llama-3.1-70b-instruct",
    "mistralai/mistral-large",
    "qwen/qwen-2.5-72b-instruct",
    "deepseek/deepseek-chat",
]


class OpenRouterClient(ChatGPTAPI):
    def __init__(self, key, language, api_base=None, model_name=None, **kwargs) -> None:
        super().__init__(key, language)
        # Use custom model if provided, otherwise use default list
        if model_name:
            self.model_list = [model_name]
        else:
            self.model_list = OPENROUTER_MODEL_LIST
        self.api_url = str(api_base) if api_base else "https://openrouter.ai/api/v1"
        self.openai_client = OpenAI(api_key=key, base_url=self.api_url)

    def rotate_model(self):
        # Use the first model in the list (or the custom model specified)
        self.model = self.model_list[0]
