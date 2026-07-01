#5. Generating Mutiple Prompts Dynamically using Lists and Strings

def generate_prompts_from_data(data_list):
    prompts = []
    for item in data_list:
        prompt = f'Explain {item} in simple terms.'
        prompts.append(prompt)
    return prompts

# Sample Data List
data_list = ['quantum computing', 'machine learning', 'blockchain technology']

# Generate Prompts 
prompts = generate_prompts_from_data(data_list)

# Print Generated Prompts
for prompt in prompts:
    print(prompt)
