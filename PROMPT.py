from google import genai
import config

client = genai.Client(api_ley = config.GEMINI_API_KEY)

def generate_response(prompt):
    response = client.models.generate_content(
        model = "gemini-2.0-flash",
        contents = prompt
    )
    return response.text

def silly_prompt():
    print("Welcome to the AI Prompt Engineering tutorial !")
    print("In this activity, we will learn about **Clarity and Specificity** and **Contextual Information in crafting prompts for AI.")
    print("\nLet's start b crafting a vague prompt, making it more specific, and then adding context.")

    vague_prompt = input("\nPlease enter a vague prompt (eg., 'Tell me about technology'):")
    print(f"Your vague prompt: {vague_prompt}")
    vague_response = generate_response(vague_prompt)
    print("\nAI's response to the vague prompt:")
    print(vague_response)

    specific_prompt = input("\nNow, make the prompt more specific (eg., 'Explain how AI works in self-driving cars'):")
    print(f"Your specific prompt: {specific_prompt}")
    specific_response = generate_response(specific_prompt)
    print("\nAI's response to the specific prompt:")
    print(specific_response)

    contextual_prompt = input("\nNow, add context to your specific prompt (eg., 'Given the advancements in automobile vehicles, explain how AI is used in self-driving cars to make real-time driving decisions'):")
    print(f"Your contextual prompt: {contextual_prompt}")
    contextual_response = generate_response(contextual_prompt)
    print("\nAI's response to the contextual prompt:")
    print(contextual_response)

    print("\n--- Reflection ---")
    print("1. How did the AI's response change when the prompt was made more specific ?")
    print("2. How did the AI's response improve with the added context ?")
    print("3. Which prompt produces the most relevant and tailored response ? Why? ")

silly_prompt()