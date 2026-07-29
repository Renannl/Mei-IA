from ollama import chat


class OllamaProvider:
    def chat(self, messages):
        response = chat(
            model="qwen3:8b",
            messages=messages
        )

        return response["message"]["content"]