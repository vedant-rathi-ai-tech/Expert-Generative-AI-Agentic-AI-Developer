#2. Creating Prompts Based on User Inputs
 
# Example of creating a prompt based on user inputs
def create_prompt():
    topic = input('Enter a topic for the story:')
    tone = input('Enter the tone of the story (e.g., humorous, serious, adventurous):')
    
    prompt = f'Write a {tone} story about {topic}'
    
    return prompt

# Generate the prompt based on user inputs
user_prompt = create_prompt()
print('Generated Prompt:', user_prompt) 


'''
f-string : The f before the string indicates that it is a formatted string. 
It allows you to embed expressions inside string , using curly braces {}.
'''
