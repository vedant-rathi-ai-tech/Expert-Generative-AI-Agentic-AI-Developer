#3. Generating prompt using python loop

topics = ['Artificial Intelligence', 'Machine Learning', 'Data Science','Space Exploration']
tones = ['serious', 'humorous', 'inspirational']

# Create a list of prompts based on combinations of topics and tones
prompts = []

for topic in topics:
    for tone in tones:
        prompt = f'Write a {tone} article about {topic}.'
        prompts.append(prompt)
        
# Print the generated prompts
for prompt in prompts:
    print(prompt)