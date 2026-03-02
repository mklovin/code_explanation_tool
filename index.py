import os
from dotenv import load_dotenv
from explainer import code_explainer
import gradio as gr


def main():
    load_dotenv()

    api_key = os.getenv('OPENAI_API_KEY')
    model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')

    if not api_key:
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your OpenAI API key.")
        return

    explainer = code_explainer(model=model, api_key=api_key)

    def explain_code(code_input):
        result = ""
        for chunk in explainer.explain(code_input):
            result += chunk
            yield result  

    ui = gr.Interface(
        fn=explain_code,
        inputs=gr.Code(label="Paste your code here", language=None),
        outputs=gr.Markdown(label="Explanation"),
        title="Code Explainer",
        description="Paste any code snippet and get a clear, step-by-step explanation.",
    )

    ui.launch()


if __name__ == "__main__":
    main()