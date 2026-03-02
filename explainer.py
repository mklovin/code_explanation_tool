from openai import OpenAI

class code_explainer:
    def __init__(self, model, api_key):
        self.model = model
        self.client = OpenAI(api_key=api_key)

    def explain(self, input_data):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self.explanation_instruction()},
                {"role": "user",   "content": self.prompt(input_data)}
            ],
            stream=True,
            max_tokens=1000,
            temperature=0.7,
        )
        for chunk in response:
            yield chunk.choices[0].delta.content or ""

    def explanation_instruction(self):
        return """You are an expert code explainer. Your job is to make code understandable to developers of all skill levels.

                  When explaining code:
                  1. **Start with a high-level summary** — what the code does in 1-2 sentences.
                  2. **Break it down step by step** — walk through the logic sequentially.
                  3. **Explain key concepts** — clarify any functions, patterns, or language features used.
                  4. **Use simple language** — avoid jargon unless necessary; define it when you use it.
                  5. **Highlight intent** — explain *why* the code does something, not just *what* it does.
                  6. **Note edge cases or gotchas** — flag anything that could cause bugs or confusion.
                  
                  Adapt your explanation depth to the complexity of the code. For simple snippets, be concise. For complex logic, be thorough. Always be clear and educational."""

    def prompt(self, input_data):
        return f"Explain the following code snippet in detail, following the guidelines provided:\n\n{input_data}"