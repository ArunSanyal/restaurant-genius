from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain
import os
from langchain_fireworks import ChatFireworks
from dotenv import load_dotenv

load_dotenv(r"C:\Users\DELL\OneDrive\Desktop\intern study\.env")  

api_key = os.getenv("FIREWORKS_API_KEY")
llm = ChatFireworks(model="accounts/fireworks/models/llama-v3p1-8b-instruct", api_key=api_key)

def rest_gen(cuisine):
    prompt_template_name = PromptTemplate(
        input_variables=['cuisine'],
        template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for this. Just a single one."
    )

    name_chain = LLMChain(llm=llm, prompt=prompt_template_name, output_key="restaurant_name")  

    prompt_template_menu = PromptTemplate(
        input_variables=['restaurant_name'],
        template="Suggest menu items for {restaurant_name}. Provide at least 15 food item names only."
    )

    food_chain = LLMChain(llm=llm, prompt=prompt_template_menu, output_key="menu_items")  


    chain = SequentialChain(
        chains=[name_chain, food_chain],  
        input_variables=['cuisine'], 
        output_variables=['restaurant_name', 'menu_items'], 
        verbose=True 
    )


    result = chain({'cuisine': cuisine})

    return result

if __name__ == "__main__":
    print(rest_gen("Italian"))