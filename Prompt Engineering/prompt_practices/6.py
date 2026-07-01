#6. Advanced Prompt Engineering

def create_stepwise_prompt(context):
    step1_prompt = f'Summarize this text: {context}'
    
    # Generate the AI summary(sample)
    ai_summary = 'This is a summary of the provided text.'
    
    step2_prompt = f'Based on the summary : {ai_summary}, answer the following question: What are the key points?'
    
    return step1_prompt, step2_prompt

context = "Artificial Intelligence (AI) is a branch of computer science that focuses on creating intelligent machines that can perform tasks that typically require human intelligence. AI has various applications, including natural language processing, computer vision, and robotics."

step1,step2 = create_stepwise_prompt(context)

print("Step 1 Prompt:", step1)
print("Step 2 Prompt:", step2)