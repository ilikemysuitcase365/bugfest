from google import genai
import config
client = genai.Clien(api_key=config.GEMINI_API_KEY)
def generate_response(prompt):
    response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
    return response.text
def prompt_engineering_activity():
  print("welcome to prompt engineering activity!")
  vauge_prompt = input("enter a vauge prompt:")
  print("\nAi's response to vauge prompt:")
  print(generate_response(vauge_prompt))
  specific_prompt = input("\nenter a specific prompt:")
  print("\nAi's response to specific prompt:")
  print(generate_response(specific_prompt))
  contextual_prompt = input("\nenter a contextual prompt:")
  print("\nAi's response to contextual prompt:")
  print(generate_response(contextual_prompt))
  print("\n---Reflection---")
  print("1. How did the AI's response change with more specific instructions?")
  print("2. What role does context play in shaping the AI's output?")
  print("3. Can you think of scenarios where vauge prompts might be preferable?")
  prompt_engineering_activity()