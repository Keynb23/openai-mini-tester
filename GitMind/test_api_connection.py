import os
from openai import OpenAI

# The client automatically uses the OPENAI_API_KEY environment variable
client = OpenAI()

try:
    # 🌟 A quick and cheap test using gpt-4o-mini
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello to the world in a brief, excited tone."}
        ],
        max_tokens=20 
    )
    
    # Print the model's response
    print(response.choices[0].message.content)
    
    # 💰 Print a very basic estimation of the token usage
    usage = response.usage
    print(f"\nTotal Tokens Used: {usage.total_tokens}")
    print(f"Input (Prompt) Tokens: {usage.prompt_tokens}")
    print(f"Output (Response) Tokens: {usage.completion_tokens}")

except Exception as e:
    print(f"An error occurred: {e}")
    print("\nPlease ensure your OPENAI_API_KEY environment variable is set correctly.")