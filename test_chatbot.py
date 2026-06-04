from chatbot import get_chatbot_response

def test_chatbot():
    print("Running chatbot tests...")
    
    # Test cases: (Input, Expected substring in response)
    test_cases = [
        ("hello", "Hi!"),
        ("how are you", "I'm doing well"),
        ("what is your name", "simple rule-based chatbot"),
        ("bye", "Goodbye!"),
        ("random string", "don't quite understand"),
        ("HELLO  ", "Hi!"), # Check normalization (case & whitespace)
    ]
    
    success = True
    for user_input, expected_substring in test_cases:
        response = get_chatbot_response(user_input)
        if expected_substring.lower() not in response.lower():
            print(f"FAIL: Input '{user_input}' expected response containing '{expected_substring}', got '{response}'")
            success = False
        else:
            print(f"PASS: Input '{user_input}' -> '{response}'")
            
    if success:
        print("\nAll tests passed successfully!")
    else:
        print("\nSome tests failed.")

if __name__ == "__main__":
    test_chatbot()
