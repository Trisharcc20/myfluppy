import google.generativeai as genai

# 🔑 Replace with your real API key from Google AI Studio
genai.configure(api_key="AIzaSyC-99DunLJEAivuSodymcZpmoit3dEK4R4")

# Choose model
model = genai.GenerativeModel("gemini-1.5-flash")

# Generate response
response = model.generate_content("Hello Gemini, how are you?")

print(response.text)
