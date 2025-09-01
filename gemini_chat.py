import google.generativeai as genai

# ✅ Replace with your own API key (keep it secret!)
genai.configure(api_key="AIzaSyC-99DunLJEAivuSodymcZpmoit3dEK4R4")

# Load the Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

print("🤖 Gemini Chat started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Gemini: Goodbye! 👋")
        break

    response = model.generate_content(user_input)
    print("Gemini:", response.text, "\n")
