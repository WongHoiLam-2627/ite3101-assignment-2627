import os
from google.oauth2 import service_account

import vertexai
from vertexai.language_models import TextGenerationModel
from vertexai.generative_models import GenerativeModel

dirname = os.path.dirname(__file__)
key_file_path = os.path.abspath(os.path.join(
    dirname, '..', '..', 'service_account_key.json'))
credentials = service_account.Credentials.from_service_account_file(
    key_file_path, scopes=['https://www.googleapis.com/auth/cloud-platform'])

parameters = {
    "max_output_tokens": 1024,
    "temperature": 0.2,
    "top_p": 0.8,
    "top_k": 40
}

# https://cloud.google.com/vertex-ai/docs/generative-ai/text/test-text-prompts#generative-ai-test-text-prompt-python_vertex_ai_sdk
def predict(prompt: str) -> str:

    vertexai.init(project=credentials.project_id,
                  location="asia-northeast1", credentials=credentials)

    model = GenerativeModel("gemini-3.5-flash")
    chat_session = model.start_chat()
    response = model.generate_content(prompt)
    #response = model.predict(prompt,
    #                         **parameters
    #                         )
    print(response.text)
    return response.text

"""
Gemini Model Version:
https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions

predict("What is the color of apple?")
predict("What is the color of banana?")
predict("3 - 2 = ")
predict("Write Python code print out 'Hello World!' ")
"""