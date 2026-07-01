#7. Using prompt templates with f-strings

def generate_flexible_prompt(action,subject,tone):
    prompt = f'Write a {tone} {action} about {subject}.'
    return prompt

# Example usage
action = 'story'
suject = 'the first human on Mars'
tone = 'inspirational'

# Generate the prompt
prompt = generate_flexible_prompt(action, suject, tone)
print(prompt)