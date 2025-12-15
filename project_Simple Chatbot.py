import random
import datetime


class SimpleChatbot:
    """A friendly chatbot"""

    def __init__(self, name="Buddy"):
        self.name = name
        self.user_name = ""

        # Responses for different types of messages
        self.greetings = ["Hello!", "Hi there!", "Hey!", "Greetings!"]
        self.farewells = ["Goodbye!", "See you later!", "Bye!", "Take care!"]
        self.thanks = ["You're welcome!", "Happy to help!", "No problem!", "Anytime!"]

        # Keywords and responses
        self.responses = {
            "how are you": [
                "I'm doing great, thanks for asking!",
                "I'm fine! How about you?",
                "Feeling fantastic!"
            ],
            "your name": [
                f"My name is {self.name}!",
                f"I'm {self.name}, nice to meet you!",
                f"They call me {self.name}!"
            ],
            "what can you do": [
                "I can chat with you, tell jokes, and answer simple questions!",
                "I'm here to chat and keep you company!",
                "I can have a conversation, tell the time, and more!"
            ],
            "joke": [
                "Why don't scientists trust atoms? Because they make up everything!",
                "What do you call a bear with no teeth? A gummy bear!",
                "Why did the scarecrow win an award? He was outstanding in his field!",
                "What do you call a fake noodle? An impasta!"
            ],
            "time": [
                f"The current time is {datetime.datetime.now().strftime('%H:%M')}",
                f"It's {datetime.datetime.now().strftime('%I:%M %p')} right now"
            ],
            "date": [
                f"Today is {datetime.datetime.now().strftime('%B %d, %Y')}",
                f"The date is {datetime.datetime.now().strftime('%m/%d/%Y')}"
            ]
        }

    def respond(self, user_input):
        """Generate a response based on user input"""
        # Convert to lowercase for easier matching
        message = user_input.lower().strip()

        # Check for empty input
        if not message:
            return "I didn't catch that. Could you say something?"

        # Greetings
        if any(word in message for word in ["hello", "hi", "hey", "greetings"]):
            response = random.choice(self.greetings)
            if not self.user_name:
                response += " What's your name?"
            else:
                response += f" {self.user_name}!"
            return response

        # Farewells
        if any(word in message for word in ["bye", "goodbye", "see you", "exit"]):
            return random.choice(self.farewells)

        # Thanks
        if any(word in message for word in ["thank", "thanks"]):
            return random.choice(self.thanks)

        # Name capture
        if "my name is" in message:
            parts = message.split("my name is")
            if len(parts) > 1:
                self.user_name = parts[1].strip().capitalize()
                return f"Nice to meet you, {self.user_name}!"

        # Check keyword responses
        for keyword, responses in self.responses.items():
            if keyword in message:
                return random.choice(responses)

        # Default responses
        default_responses = [
            "That's interesting! Tell me more.",
            "I see. What else would you like to talk about?",
            "Hmm, I'm not sure about that. Can you rephrase?",
            "Interesting! What do you think about it?",
            "I'd love to know more about that!"
        ]

        return random.choice(default_responses)

    def chat(self):
        """Main chat loop"""
        print(f"🤖 {self.name}: Hello! I'm {self.name}, your friendly chatbot!")
        print(f"🤖 {self.name}: Type 'bye' or 'exit' to end our chat.\n")

        while True:
            user_input = input("You: ")

            if not user_input.strip():
                continue

            # Check for exit
            if user_input.lower() in ["bye", "goodbye", "exit", "quit"]:
                print(f"🤖 {self.name}: {random.choice(self.farewells)}")
                break

            # Get response
            response = self.respond(user_input)
            print(f"🤖 {self.name}: {response}\n")


# Create and run the chatbot
if __name__ == "__main__":
    bot = SimpleChatbot("Buddy")
    bot.chat()