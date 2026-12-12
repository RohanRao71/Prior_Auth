from openai import OpenAI
from dotenv import load_dotenv
import os
import json 
import chromadb
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

docling_approach=True

load_dotenv()

#env variables

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")


#data_path = f"{BASE_DIR}/output_jsons/merged_jsons/merged_{curr_policy}.json"
#tree_path=f"{BASE_DIR}/output_trees/tree_{curr_policy}.txt"

tree_path=f"{BASE_DIR}/workflow/UHC/doc_list/procedure_directory/Medical-Record-Requirements-for-Pre-Service.txt"
json_data_path=f"{BASE_DIR}/workflow/UHC/doc_list/json/Medical-Record-Requirements-for-Pre-Service.json"
cpt_map_path=f"{BASE_DIR}/table_scripts/UHC/policy_docs/CPT_map.json"

with open(cpt_map_path, "r", encoding="utf-8") as f:
    cpt_map = json.load(f)
with open(tree_path, "r", encoding="utf-8") as f:
    tree=f.read()
with open(json_data_path, "r", encoding="utf-8") as f:
    data = json.load(f)



prompt_2='''Use the following structure tree - {}
            to help answer the question - {}. This is the procedure given by the user - {}.
            This is the relevant policy - {}.
            You must output a list of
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

prompt_3='''Use the context - {} to answer the question - {}. This is the procedure given by the user -  
            This is additional medical policy context - {}.
            This is the policy - {}. This is the procedure name - {}. This is the CPT code - {}.
            Answer the question using only the supplied policy context.
            Be complete but concise.
            You need to extract things such as medical necessity criterion,
            AND/OR logic between criterion, thresholds in criterion (some kind of criteria which
            can be represented with numbers and <,>,=. Like > 6 weeks), exceptions,
            documentation required. 
            The output should contain:
            1. A list of medical necessity indications (Do not miss out on any)
            2. A list of non-indications (If none are present, do not create any)
            3. Important exceptions (If none are present, do not create any)
            4. A list of documents required to be submitted for a prior authorization request based on context and medical necessity guidelines.
               Each item stated in the documentation section must be accompanied by:
               a. The corresponding medical necessity criterion
               b. The specific condition/category the criterion comes under (Can be None if not applicable)
               c. Logic (AND/OR logic for the criterion. If all of multiple conditions are required or some of multiple. Can be None)
               d. Threshold (Any numerical threshold associated with the criterion for which the document is needed.
                  Can be represented with numbers and <,>,=. Like > 6 weeks. Can be None.)
               e. Exception/Exclusion (Any exception regarding the criterion. Can be None.)
               f. Source (Briefly cite the source text relevant to the current criterion being discussed.)
            Do not repeat the question.
            Do not provide information not present in the context. 
                
            Use only the part which concerns the mentioned procedure as context. If
            no part of the context contains the exact name of the mentioned procedure,
            you may use your judgement to determine if the context concerns a 
            procedure relevant to/under the mentioned procedure or not.
            Do not use irrelevant blocks from the context.
            
            The output must be a json in this format:

            {{"Query":
            {{"Question":,
              "CPT":,
              "Procedure_name":}}
            }},
            "Payer":"UHC",
            "Prior auth required":Yes/No/AddOn/Unsure,
            "Policy Name": ,
            "Medical Necessity Criteria":[
                {{"Criterion ID":,
                  "Criterion":,
                  "Condition/Indication":,
                  "Logic":,
                  "Threshold":,
                  "Exception/Exclusion":,
                  "Document required":,
                  "Source text":,
                }}
            ],
            "Non-Indications":[],
            "Important criteria & exceptions":[],
            }}

            Make sure it can be rendered as a json in markdown.
        '''

llm_provider = "groq"

if llm_provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )
elif llm_provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

def main(input_details,cpt_data,context):
    #question = input("Ask a question: ")
    cpt=cpt_data.get("cpt")
    question=input_details.get("question")
    procedure=cpt_data.get("procedure")
    policy_name=cpt_data.get("source")

    token_usage_json=f"{BASE_DIR}/UHC/token_usage/usage.json"
    token_usage_txt=f"{BASE_DIR}/UHC/token_usage/usage.txt"
    os.makedirs(f"{BASE_DIR}/UHC/token_usage",exist_ok=True)
    os.makedirs(f"{BASE_DIR}/UHC/output",exist_ok=True)
    try:
        with open(token_usage_json, "r", encoding="utf-8") as f:
            token_usage_data=json.load(f)
    except:
        with open(token_usage_json, "w", encoding="utf-8") as f:
            json.dump([],f)
        with open(token_usage_json, "r", encoding="utf-8") as f:
            token_usage_data=json.load(f)

    token_output={
        "Query":question,
        "Call_1":{},
        "Call_2":{}
    }
    total_usage=0
    response = llm.invoke(prompt_2.format(tree,question,procedure,policy_name))
    print(response.content)
    usage_metadata=response.usage_metadata
    usage_metadata["call"]=1
    token_output["Call_1"]=usage_metadata
    total_usage = total_usage+usage_metadata["total_tokens"]
    print(token_output)
    with open(token_usage_txt, "a", encoding="utf-8") as file:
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
    
    response_final = llm.invoke(prompt_3.format(context_str,question,context,policy_name,procedure,cpt))
    #print(response_final.content)
    usage_metadata=response_final.usage_metadata
    usage_metadata["call"]=2
    token_output["Call_2"]=usage_metadata
    total_usage = total_usage+usage_metadata["total_tokens"]
    token_output["Query_usage"]=total_usage
    print(token_output)
    token_usage_data.append(token_output)

    with open(token_usage_json, "w", encoding="utf-8") as file:
        json.dump(token_usage_data,file,indent=4)
    with open(token_usage_txt, "a", encoding="utf-8") as file:
        file.write(" \n")
        file.write(f"Call 2:\n")
        for item in usage_metadata:
            file.write(f"{item}: {usage_metadata[item]}\n")
        file.write("\n")
        file.write(f"Query token usage: {total_usage}\n")
        file.write(" \n")

    with open(f"{BASE_DIR}/UHC/output/context_blocks.txt", "w", encoding="utf-8") as f:
        f.write(context_str)

    with open(f"{BASE_DIR}/UHC/output/groq_output.txt", "a", encoding="utf-8") as output_file:
        output_file.write(response_final.content)

    with open(f'{BASE_DIR}/UHC/output/groq_output.md', 'a', encoding="utf-8") as md_output_file:
        md_output_file.write("Query: ")
        md_output_file.write(question)
        md_output_file.write("\n\n")
        md_output_file.write(response.text)
        md_output_file.write("\n\n")
        md_output_file.write(response_final.content)
        md_output_file.write("\n\n")
    
    return response_final.content

