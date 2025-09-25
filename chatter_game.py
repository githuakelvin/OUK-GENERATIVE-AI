import random

class AICharacter:
    def __init__(self, name, personality):
        self.name = name
        self.personality = personality
        self.context = []
        
    def respond(self, message):
        # Simple response generation based on personality
        responses = {
            "wise mentor": [
                f"As a wise mentor, I would say that {message} is an interesting thought. Consider this perspective...",
                f"In my experience, when people say '{message}', they often find that...",
                f"The wisdom of the ages suggests that {message.lower()} is a path worth exploring further."
            ],
            "funny comedian": [
                f"Haha! {message}? That's hilarious! Here's what I think: Why did the chicken cross the road? To say '{message}' of course!",
                f"{message}? That reminds me of a joke...",
                f"LOL! You said '{message}' - that's comedy gold!"
            ],
            "mysterious stranger": [
                f"*whispers* {message}... yes, I know of what you speak... but do you know the true meaning?",
                f"{message}... interesting. The stars suggest there's more to this than meets the eye.",
                f"You seek answers about '{message}'... but are you prepared for the truth?"
            ],
            "enthusiastic friend": [
                f"OMG! {message} That's AMAZING! Tell me more about that!",
                f"WOW! I LOVE that you said '{message}'! That's SO interesting!!!",
                f"{message.upper()}?!?! That's INCREDIBLE! I'm so excited to talk about this!"
            ],
            "sarcastic critic": [
                f"Oh great, another person saying '{message}'. How original.",
                f"Wow, '{message}'? I've never heard THAT before. *slow clap*",
                f"Fascinating. You actually think '{message}' is worth discussing? How... cute."
            ],
            "helpful assistant": [
                f"I'd be happy to help with '{message}'. Here's what I can tell you...",
                f"Regarding '{message}', I found some information that might be useful...",
                f"Let me assist you with '{message}'. Here are some options..."
            ]
        }
        
        # Add user message to context (keep last 5 exchanges)
        self.context.append(f"User: {message}")
        if len(self.context) > 10:  # Keep last 5 exchanges (2 lines each)
            self.context = self.context[-10:]
            
        # Generate response
        response = random.choice(responses.get(self.personality.lower(), 
                            ["I'm not sure how to respond to that."]))
        
        # Add AI response to context
        self.context.append(f"{self.name}: {response}")
        
        return response

def main():
    # Create AI characters
    personalities = [
        ("Wise Mentor", "wise mentor"),
        ("Funny Comedian", "funny comedian"),
        ("Mysterious Stranger", "mysterious stranger"),
        ("Enthusiastic Friend", "enthusiastic friend"),
        ("Sarcastic Critic", "sarcastic critic"),
        ("Helpful Assistant", "helpful assistant")
    ]
    
    print("Welcome to the AI Chatter Game!")
    print("You can chat with different AI personalities.")
    print("Type 'quit' to exit the game.\n")
    
    # Create AI characters
    ai_characters = {}
    for i, (name, personality) in enumerate(personalities, 1):
        ai_characters[str(i)] = AICharacter(name, personality)
    
    while True:
        # Show menu
        print("\nChoose a personality to chat with:")
        for i, (name, _) in enumerate(personalities, 1):
            print(f"{i}. {name}")
        print(f"{len(personalities) + 1}. Exit")
        
        # Get user choice
        choice = input("\nEnter your choice (1-7): ")
        
        # Check for exit condition
        if choice == str(len(personalities) + 1) or choice.lower() == 'quit':
            print("\nThanks for playing! Goodbye!")
            break
            
        # Validate choice
        if choice not in ai_characters:
            print("\nInvalid choice! Please try again.")
            continue
            
        # Get the selected AI character
        ai = ai_characters[choice]
        print(f"\nYou are now chatting with: {ai.name} ({ai.personality})")
        print("Type 'back' to return to the main menu.\n")
        
        # Chat with the selected AI
        while True:
            user_input = input("You: ").strip()
            
            # Check if user wants to go back to main menu
            if user_input.lower() == 'back':
                print(f"\nReturning to main menu...\n")
                break
                
            # Check for exit condition
            if user_input.lower() == 'quit':
                print("\nThanks for playing! Goodbye!")
                return
                
            # Get AI response
            response = ai.respond(user_input)
            print(f"\n{ai.name}: {response}\n")

if __name__ == "__main__":
    main()
