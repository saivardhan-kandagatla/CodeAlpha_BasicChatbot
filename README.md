# Basic Chatbot

A simple, rule-based interactive chatbot implemented in Python.

## Preview

Here is a preview of the chatbot running in the terminal:

![Chatbot CLI Output](screenshots/output.png)

## Features
- **Greeting Responses**: Recognizes inputs like "hello", "hi", "hey", and greets the user.
- **Status / Chatting**: Responds to "how are you" and follow-ups ("fine", "bad").
- **Identity**: Identifies itself when asked "what is your name" or "who are you".
- **Help Guide**: Suggests supported inputs when the user types "help" or asks something unrecognized.
- **Exit Condition**: Gracefully closes when the user types "bye", "goodbye", "exit", or "quit".
- **Input Normalization**: Normalizes inputs (strips extra whitespace and ignores letter casing) so variations like `  HELLO ` are correctly understood.

## Key Python Concepts Used
1. **`if-elif-else`**: Evaluates different user input strings to determine the appropriate response rule.
2. **Functions**: Encapsulates the response logic (`get_chatbot_response`) and the runner interface (`start_chatbot`).
3. **Loops**: Implements a `while True` loop to keep the chat interface running until the exit condition is met.
4. **Input/Output**: Uses `input()` to prompt for user queries and `print()` to output the chatbot responses.

## Project Structure
```text
README.md
├── screenshots
│   └── output.png
├── requirements.txt
├── chatbot.py
└── test_chatbot.py
```

## How to Run

1. Make sure you have Python installed.
2. Open your terminal in this directory.
3. Install standard requirements (optional, as only the standard library is used):
   ```bash
   pip install -r requirements.txt
   ```
4. Run the chatbot using the following command:
   ```bash
   python chatbot.py
   ```

## How to Run Tests

To verify that the rule-based logic works without launching the interactive loop, run:
```bash
python test_chatbot.py
```

