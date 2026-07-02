import ollama

def call_llm(prompt):
    """
        Calls Ollama LLM and returns the response.
        """
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response