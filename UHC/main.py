from openai import OpenAI
from dotenv import load_dotenv
import os
import json 
import chromadb
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

docling_approach=True

load_dotenv()

#env variables

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")

providers = ["Cigna","UHC"] 
provider="UHC"
curr_policy="ACDF"
#data_path = f"/home/boston/Projects/PDF_structure/output_jsons/merged_jsons/merged_{curr_policy}.json"
#tree_path=f"/home/boston/Projects/PDF_structure/output_trees/tree_{curr_policy}.txt"
if provider=="UHC":
    tree_path="/home/boston/Projects/PDF_structure/UHC/procedure_directory/Documentation_requirements_UHC.txt"
    json_data_path="/home/boston/Projects/PDF_structure/UHC/output_table_json/Documentation_requirements_UHC.json"
    with open(tree_path,"r") as f:
        tree=f.read()
    with open(json_data_path,"r") as f:
        data = json.load(f)



prompt_2='''Use the following structure tree - {}
            to help answer the question - {}. You must output a list of
            the exact section ids where the answer can be found. If leaf ids
            are required then output them as well.
            Output should look like this - 
            S1
            S2
            and so on.
            If you don't see a detailed structure tree (less than about 4 levels), then
            just output a single relevant section id.
            Make sure to focus on only one area of the tree.
            If there are two consecutive sections with the same name,
            include both section ids. Include any relevant subsection ids as well.
            If no part of the context contains the exact name of the mentioned procedure,
            you may use your judgement to determine if the context concerns a 
            procedure relevant to/under the mentioned procedure or not.
            Do not output anything else. If the question doesnt make sense
            given the context, tell the user so.'''

prompt_3='''Use the context - {} to answer the question - {}. 
            Answer the question using only the supplied policy context.
            Be complete but concise.
            You need to list what documentation would be required 
            for a prior auth request. Cite your source content briefly at each section.
            Do not repeat the question.
            Do not provide information not present in the context. 
                
            Use only the part which concerns the mentioned procedure as context. If
            no part of the context contains the exact name of the mentioned procedure,
            you may use your judgement to determine if the context concerns a 
            procedure relevant to/under the mentioned procedure or not.
            Do not use irrelevant blocks from the context.
            
            The output must be a json in this format:

            {{"Query":,
            "Policy Name":,
            "Documentation required":
                {{"Document":,
                  "Reason":
                }}
            }}

            Make sure it can be rendered as a json in markdown.
        '''

groq_llm = ChatGroq(
    api_key=groq_api_key,model=groq_model
)

def main():
    question = input("Ask a question: ")
    if question == "q":
        return 
    token_usage_json="/home/boston/Projects/PDF_structure/UHC/token_usage/usage.json"
    token_usage_txt="/home/boston/Projects/PDF_structure/UHC/token_usage/usage.txt"
    try:
        with open(token_usage_json,"r") as f:
            token_usage_data=json.load(f)
    except:
        with open(token_usage_json,"w") as f:
            json.dump([],f)
        with open(token_usage_json,"r") as f:
            token_usage_data=json.load(f)

    token_output={
        "Query":question,
        "Call_1":{},
        "Call_2":{}
    }
    total_usage=0
    response = groq_llm.invoke(prompt_2.format(tree,question))
    print(response.content)
    usage_metadata=response.usage_metadata
    usage_metadata["call"]=1
    token_output["Call_1"]=usage_metadata
    total_usage = total_usage+usage_metadata["total_tokens"]
    print(token_output)
    with open(token_usage_txt,"a") as file:
        file.write(f"Query: {question}\n \nCall 1:\n")
        for item in usage_metadata:
            file.write(f"{item}: {usage_metadata[item]}\n")
        file.write("\n")
    section_ids=response.content
    selected_blocks=[]
    data_lookup={section["id"]:section for section in data}
    context_str=""  
    for item in section_ids.splitlines():
        context_str+=data_lookup[item]["Service"]
        context_str+="\n"
        context_str+=data_lookup[item]["Requirements"]
        context_str+="\n"
        context_str+="\n"
    
    response_final = groq_llm.invoke(prompt_3.format(context_str,question))
    #print(response_final.content)
    usage_metadata=response_final.usage_metadata
    usage_metadata["call"]=2
    token_output["Call_2"]=usage_metadata
    total_usage = total_usage+usage_metadata["total_tokens"]
    token_output["Query_usage"]=total_usage
    print(token_output)
    token_usage_data.append(token_output)

    with open(token_usage_json,"w") as file:
        json.dump(token_usage_data,file,indent=4)
    with open(token_usage_txt,"a") as file:
        file.write(" \n")
        file.write(f"Call 2:\n")
        for item in usage_metadata:
            file.write(f"{item}: {usage_metadata[item]}\n")
        file.write("\n")
        file.write(f"Query token usage: {total_usage}\n")
        file.write(" \n")

    with open("/home/boston/Projects/PDF_structure/UHC/output/context_blocks.txt","w") as f:
        f.write(context_str)

    with open("/home/boston/Projects/PDF_structure/UHC/output/groq_output.txt","a") as output_file:
        output_file.write(response_final.content)

    with open('/home/boston/Projects/PDF_structure/UHC/output/groq_output.md','a') as md_output_file:
        md_output_file.write("Query: ")
        md_output_file.write(question)
        md_output_file.write("\n\n")
        md_output_file.write(response.text)
        md_output_file.write("\n\n")
        md_output_file.write(response_final.content)
        md_output_file.write("\n\n")

main()

