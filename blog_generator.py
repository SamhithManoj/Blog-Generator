import openai
from dotenv import dotenv_values
config = dotenv_values(".env")
openai.api_key = config['API_KEY'] # Fill in your own key

def generateBlog(paragraphTopic):
    response = openai.completions.create(
        model = 'gpt-3.5-turbo-instruct',
        prompt = 'Write a paragraph about the following topic. ' + paragraphTopic,
        max_tokens = 400,
        temperature = 0.5
    )
    retrieveBlog = response.choices[0].text
    return retrieveBlog

keepWriting = True

while keepWriting:
    answer = input('Would you like to generate a paragraph? Type \'Y\' for yes, type \'N\' for no')
    if answer == 'Y':
        paragraphTopic = input('What topic would you like the generated paragraph to be about?')
        print(generateBlog(paragraphTopic))
    elif answer == 'N':
        keepWriting = False