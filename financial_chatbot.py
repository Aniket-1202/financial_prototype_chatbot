def financial_chatbot():
    print("Welcome to the TechCorp Financial Analyst Bot!")
    print("Type 'exit' or 'quit' at any time to end the session.\n")
    print("You can ask me questions like:")
    print("- What is the total revenue?")
    print("- How has net income changed over the last year?")
    print("- What are the operating expenses?")
    print("- What is the profit margin?\n")

    while True:
        # Get user input and strip any trailing/leading whitespace
        user_query = input("Ask a financial query: ").strip()

        # Exit condition
        if user_query.lower() in ['exit', 'quit']:
            print("Thank you for using the Financial Analyst Bot. Goodbye!")
            break

        # Chatbot logic using if-else statements
        if user_query.lower() == "what is the total revenue?":
            print("Bot: TechCorp's total revenue for the fiscal year 2023 is $50 million.\n")
            
        elif user_query.lower() == "how has net income changed over the last year?":
            print("Bot: The net income has increased by $5 million (a 15% increase) compared to the previous year.\n")
            
        elif user_query.lower() == "what are the operating expenses?":
            print("Bot: TechCorp's operating expenses for the year totaled $30 million.\n")
            
        elif user_query.lower() == "what is the profit margin?":
            print("Bot: The current net profit margin stands at 20%.\n")
            
        else:
            print("Bot: I'm sorry, I am a prototype and can only provide information on predefined financial queries. Please try asking one of the supported questions.\n")

# Run the chatbot
if __name__ == "__main__":
    financial_chatbot()
