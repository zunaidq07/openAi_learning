import ollama

def ask_ai(question: str):

    response = ollama.chat(
        model="gemma3",
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response["message"]["content"]

def stream_ai_response(question: str):
    stream = ollama.chat(
        model="gemma3",
        messages=[
            {"role": "user", "content": question}
        ],
        stream= True
    )

    for chunk in stream:
        yield chunk["message"]["content"]