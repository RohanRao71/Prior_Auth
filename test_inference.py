from openai import OpenAI
from dotenv import load_dotenv
import os
import json 
import chromadb
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
load_dotenv()

#env variables

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
llm_provider = "openai"


if llm_provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )
elif llm_provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

question_id=0

docling_approach=False

prompt_2='''Use the following structure tree of the policy pdf -{}
            to help answer the question - {}. This is the procedure name given by the user - {}.
            You must output a list of the exact section ids where the answer can be found. If leaf ids
            are required then output them as well.
            Output should look like this - 
            S1
            S2
            and so on.
            If you don't see a detailed structure tree (less than about 4 levels), then
            just output a single relevant section id. Do not include very high level
            general sections.
            Make sure to focus on only one area of the tree.
            If there are two consecutive sections with the same name,
            include both section ids. Include any relevant subsection ids as well.
            If no part of the context contains the exact name of the mentioned procedure,
            you may use your judgement to determine if the context concerns a 
            procedure relevant to/under the mentioned procedure or not.
            Do not output anything else. If the question doesnt make sense
            given the context, tell the user so.'''

prompt_3='''Use the context - {} to answer the question - {}. This is the procedure name
            provided by the user - {}.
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
            Do not explain your reasoning.
            Do not repeat the question.
            Do not provide information not present in the context. 
                
            Use only the part which concerns the mentioned procedure and question as context. If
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
            "Payer":"Cigna",
            "Prior auth required":Yes/No/AddOn/Unsure,
            "Policy Name": {},
            "Referred Sections":{},
            "Medical Necessity Indications":[],
            "Non-Indications":[],
            "Important criteria & exceptions":[],
            "Documentation required":[
                {{"Document":,
                  "Criterion":,
                  "Condition/Indication":,
                  "Logic":,
                  "Threshold":,
                  "Exception/Exclusion":,
                  "Source":,
                }},]
            }}

            Make sure it can be rendered as a json in markdown.
        '''



def answer_question(context,cpt_data,blocks,sections,policy):
    #while True:
        #question = input("Ask a question: ")
        '''if question == "q":
            break'''
        procedure = cpt_data.get("CPT Code Description",None)
        cpt_code = cpt_data.get("CPT Code",None)
        question = input(f"Ask question about procedure - {procedure} ({cpt_code}): ")
        
        token_usage_json="/home/boston/Projects/PDF_structure/token_usage/usage.json"
        token_usage_txt="/home/boston/Projects/PDF_structure/token_usage/usage.txt"
        with open(token_usage_json,"r") as f:
            token_usage_data=json.load(f)

        section_lookup = {section["id"]:section for section in sections}
        blocks_lookup = {block["id"]:block for block in blocks}
        token_output={
            "Query":question,
            "Call_1":{},
            "Call_2":{}
        }
        total_usage=0
        response = llm.invoke(prompt_2.format(context,question,procedure))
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

            context_str+=str(cpt_data)
            context_str+="\n"
            print(len(selected_blocks))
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

            context_str+=str(cpt_data)
            context_str+="\n"
            for item in selected_blocks:
                    content=blocks_lookup[item.strip()]["content"]
                #print(len(blocks_lookup[item]["text"]))
                    context_str+= content
                    context_str+="\n"

        response_final = llm.invoke(prompt_3.format(context_str,question,procedure,policy,selected_sections))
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

        with open("/home/boston/Projects/PDF_structure/pipeline/Cigna/output/context_blocks.txt","w") as f:
            f.write(context_str)
        
        with open("/home/boston/Projects/PDF_structure/pipeline/output/groq_output.txt","a") as output_file:
            output_file.write(response_final.content)

        with open('/home/boston/Projects/PDF_structure/pipeline/Cigna/output/groq_output.md','a') as md_output_file:
            md_output_file.write("Query: ")
            md_output_file.write(question)
            md_output_file.write("\n\n")
            md_output_file.write(response.text)
            md_output_file.write("\n\n")
            md_output_file.write(response_final.content)
            md_output_file.write("\n\n")
        
        return response_final.content

