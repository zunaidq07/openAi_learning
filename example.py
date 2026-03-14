# from ollama import chat
# from ollama import ChatResponse

# response: ChatResponse = chat(model='gemma3', messages=[
#   {
#     'role': 'user',
#     'content': 'Why is the sky blue?',
#   },
# ])
# print(response['message']['content'])
# # or access fields directly from the response object
# print(response.message.content)

import ollama

stream = ollama.chat(
    model='gemma3',
    messages=[{'role': 'user', 'content': 'Explain black holes simply'}],
    stream=True
)

for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)