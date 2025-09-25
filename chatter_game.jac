"""AI Conversation Simulator Game"""

import from byllm.llm { Model }

glob llm = Model(model_name="gemini/gemini-2.0-flash", verbose=False);

"""Generate AI response based on personality and context"""
def generate_response(message: str, context: list, personality: str) -> str by llm();

walker Chatter {
    has message: str;
    has personality: str = "friendly";
}

node conversation {
    has context: list = [];
    has mood: str = "neutral";
}

impl Chatter.chat {
    # Generate AI response
    response = generate_response(
        self.message, 
        here.context, 
        self.personality
    );
    
    # Print the conversation
    std.out("You: ", self.message);
    std.out("AI (", self.personality, "): ", response);
    std.out("---");
    
    # Add to conversation context (keep last 5 messages)
    here.context.append({"role": "user", "content": self.message});
    here.context.append({"role": "assistant", "content": response});
    
    if (here.context.length > 10) {
        here.context = here.context[-10:];  # Keep last 5 exchanges
    }
}

# Initialize conversation
walker init_conversation {
    has personalities = [
        "wise mentor", 
        "funny comedian", 
        "mysterious stranger", 
        "enthusiastic friend",
        "sarcastic critic",
        "helpful assistant"
    ];
    
    root {
        # Create conversation node
        spawn here ++> conversation();
        
        # Start multiple chat personalities
        spawn here ++> Chatter(
            message="Hello! Who are you?", 
            personality=personalities[0]
        );
        spawn here ++> Chatter(
            message="Hey there! What's up?", 
            personality=personalities[1]  
        );
        spawn here ++> Chatter(
            message="Greetings. What brings you here?", 
            personality=personalities[2]
        );
    }
}

# Main game loop
walker chat_loop {
    has user_input: str;
    
    can interact with conversation entry {
        while (true) {
            # Get user input
            std.out("\nChoose a personality to chat with:");
            std.out("1. Wise Mentor");
            std.out("2. Funny Comedian"); 
            std.out("3. Mysterious Stranger");
            std.out("4. Enthusiastic Friend");
            std.out("5. Sarcastic Critic");
            std.out("6. Helpful Assistant");
            std.out("7. Exit");
            
            choice = std.input("Enter choice (1-7): ");
            
            if (choice == "7") {
                std.out("Goodbye!");
                disengage;
            }
            
            personalities = [
                "wise mentor", "funny comedian", "mysterious stranger",
                "enthusiastic friend", "sarcastic critic", "helpful assistant"
            ];
            
            if (choice >= "1" and choice <= "6") {
                personality = personalities[int(choice) - 1];
                message = std.input("Your message: ");
                
                # Create chat instance
                spawn here ++> Chatter(
                    message=message,
                    personality=personality
                );
            } else {
                std.out("Invalid choice! Try again.");
            }
        }
    }
}

# Start the game
with entry:__main__ {
    # Initialize conversation
    root spawn init_conversation;
    
    # Start interactive chat loop
    root spawn chat_loop;
}