import ollama

def stream_response(prompt: str):

    stream = ollama.chat(
        model="gemma3",
        messages=[
            {"role": "user", "content": prompt}
        ],
        stream=True
    )

    for chunk in stream:
        yield chunk["message"]["content"]