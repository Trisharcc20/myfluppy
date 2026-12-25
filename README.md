# MyFluppy · Flask chat

A small experiment in connecting a browser chat window to Gemini through a Python server. The browser posts one message at a time. Flask sends that message to the model and returns the generated text as JSON.

[Browser interface](templates/index.html) · [Flask routes](app.py) · [Command-line client](gemini_chat.py) · [Single-file UI experiment](https://github.com/Trisharcc20/My_fluppy-)

## Request and response

| Step | Example |
| --- | --- |
| Open the page | `GET /` renders the chat template |
| Send a prompt | `POST /chat` with JSON `{"message":"What is a Python list?"}` |
| Display the reply | The page reads the `reply` field from the response |

Each call to `generate_content` receives only the current message. Previous bubbles remain visible in the interface, but the server does not send them as conversation history.

## Local setup

Before running the examples, replace any inline credentials in the Python files with a server-side environment lookup. Use your own newly issued key and a model supported by your account. The original examples reference `gemini-1.5-flash`.

```python
import os
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
```

Set `GEMINI_API_KEY` outside the repository. In an activated virtual environment, run the following from the repository root.

```sh
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open [localhost:5000](http://127.0.0.1:5000). For the terminal version, run `python gemini_chat.py` after making the same configuration change. Type `exit` to quit.

This is a local prototype. A public deployment would need input validation, request limits and error handling for failed model calls.
