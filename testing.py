from openai import OpenAI
from dotenv import load_dotenv
import os
import json 
import chromadb
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

docling_approach=False

load_dotenv()

#env variables

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
provider = "openai"

insurance_companies = ["Cigna","UHC"] 
insurance_company="Cigna"
curr_policy="ACDF"
#data_path = f"/home/boston/Projects/PDF_structure/output_jsons/merged_jsons/merged_{curr_policy}.json"
#tree_path=f"/home/boston/Projects/PDF_structure/output_trees/tree_{curr_policy}.txt"

if docling_approach:

    if insurance_company=="UHC":
        tree_path=f"/home/boston/Projects/PDF_structure/pipeline/UHC/output_trees/tree_{curr_policy}.txt"
        json_data_path=f"/home/boston/Projects/PDF_structure/pipeline/UHC/output_jsons/merged_jsons/merged_{curr_policy}.json"
        with open(tree_path,"r") as f:
            tree=f.read()
        with open(json_data_path,"r") as f:
            data = json.load(f)

    else:
        tree_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_trees"
        json_data_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_jsons/merged_jsons"

        with open(f"{json_data_path}/merged_{curr_policy}.json","r") as f:
            data = json.load(f)
        with open(f"{tree_path}/tree_{curr_policy}.txt","r") as f:
            tree= f.read()

    
else:
    tree_path="/home/boston/Projects/PDF_structure/pymupdf/Cigna/output"
    json_data_path="/home/boston/Projects/PDF_structure/pymupdf/Cigna/jsons"

    with open(f"{json_data_path}/{curr_policy}.json","r") as f:
        data = json.load(f)
    with open(f"{tree_path}/{curr_policy}.txt","r") as f:
        tree= f.read()


prompt_2='''Use the following structure tree of the policy pdf -{}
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
            Include:
            1. Is prior authorization needed?
            2. Medical-necessity indications
            3. Non-indications
            4. Important criteria and exceptions
            Based on these guidelines, you need to list what documentation would be required 
            for a prior auth request. Cite your source content briefly at each section.
            Do not explain your reasoning.
            Do not repeat the question.
            Do not provide information not present in the context. 
                
            Use only the part which concerns the mentioned procedure as context. If
            no part of the context contains the exact name of the mentioned procedure,
            you may use your judgement to determine if the context concerns a 
            procedure relevant to/under the mentioned procedure or not.
            Do not use irrelevant blocks from the context.
            
            The output must be a json in this format:

            {{"Query":,
            "Policy Name": {},
            "Referred Sections":{},
            "Medical necessity indications":[{{"Guideline Category":,
                                                "Required findings":[],
                                                "Source":}},]
            "Non-Indications":[],
            "Important criteria & exceptions":[],
            "Documentation required":[]}}

            Make sure it can be rendered as a json in markdown.
        '''

if provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )
elif provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

def main():
    question = input("Ask a question: ")
    if question == "q":
        return 
    token_usage_json="/home/boston/Projects/PDF_structure/token_usage/usage.json"
    token_usage_txt="/home/boston/Projects/PDF_structure/token_usage/usage.txt"
    with open(token_usage_json,"r") as f:
        token_usage_data=json.load(f)
    sections=data["sections"]
    blocks=data["blocks"]
    section_lookup = {section["id"]:section for section in sections}
    blocks_lookup = {block["id"]:block for block in blocks}
    token_output={
        "Query":question,
        "Call_1":{},
        "Call_2":{}
    }
    total_usage=0
    response = llm.invoke(prompt_2.format(tree,question))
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
    context_str=""  
    if docling_approach:
        if len(section_ids.splitlines())==1:
            selected_section=section_ids.splitlines()[0].strip()
            def find_child_blocks(selected_section):
                print(section_lookup[selected_section]["title"])
                if section_lookup[selected_section]["title"].lower() in ("references","discussion"):
                    return
                
                selected_blocks.append(section_lookup[selected_section]["source_blocks"][0])
                for block in section_lookup[selected_section]["child_blocks"]:
                    selected_blocks.append(block)

                if len(section_lookup[selected_section]["child_sections"])==0:
                    return
                for section in section_lookup[selected_section]["child_sections"]:
                    find_child_blocks(selected_section=section)
            find_child_blocks(selected_section=selected_section)

        else:
            for section_id in section_ids.splitlines():
                section_id=section_id.strip()
                selected_section = section_lookup[section_id]
                retrieved_blocks = selected_section["child_blocks"]
                selected_blocks.append(section_lookup[section_id]["source_blocks"][0])
                selected_blocks.extend(retrieved_blocks)
            #print(selected_blocks)
        selected_sections = [section_lookup[section.strip()]["title"] for section in section_ids.splitlines()]
        
        #context_str+=str(cpt_data)
        context_str+="\n"
        print(selected_blocks)
        for item in selected_blocks:
            if blocks_lookup[item.strip()]["type"]=="section_header":
                level=blocks_lookup[item.strip()]["level"]
                context_str+= "#"*level
                context_str+=" "
                context_str+=blocks_lookup[item.strip()]["text"]
            else:
                content=blocks_lookup[item.strip()]["text"]
            #print(len(blocks_lookup[item]["text"]))
                context_str+= content
            context_str+="\n"

    else:
        for section_id in section_ids.splitlines():
            section_id=section_id.strip()
            selected_section = section_lookup[section_id]
            retrieved_blocks = selected_section["child_blocks"]
            selected_blocks.extend(retrieved_blocks)
        selected_sections = [section_lookup[section.strip()]["title"] for section in section_ids.splitlines()]
        
        for item in selected_blocks:
                content=blocks_lookup[item.strip()]["content"]
            #print(len(blocks_lookup[item]["text"]))
                context_str+= content
                context_str+="\n"
    
    response_final = llm.invoke(prompt_3.format(context_str,question,curr_policy,selected_sections))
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

    with open("/home/boston/Projects/PDF_structure/pipeline/output/context_blocks.txt","w") as f:
        f.write(context_str)

    with open("/home/boston/Projects/PDF_structure/pipeline/output/groq_output.txt","a") as output_file:
        output_file.write(response_final.content)

    with open('/home/boston/Projects/PDF_structure/pipeline/output/groq_output.md','a') as md_output_file:
        md_output_file.write("Query: ")
        md_output_file.write(question)
        md_output_file.write("\n\n")
        md_output_file.write(response.text)
        md_output_file.write("\n\n")
        md_output_file.write(response_final.content)
        md_output_file.write("\n\n")

main()

