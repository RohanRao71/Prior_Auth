from openai import OpenAI
from dotenv import load_dotenv
import os
import json 
import chromadb
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain.agents import create_agent

load_dotenv()

#env variables

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
llm_provider = "openai"

evaluate_criteria=True

if llm_provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )

elif llm_provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

prompt_1 = '''You are a medical expert who has a lot of experience with medical policy documents.
            You have to use input provided to you to understand what kind of information is important
            and determine where to look in a medical policy document.
            You will be given the structure tree of a policy pdf as well as a procedure
            and the user's condition/diagnosis as input.
            You must output a list of the exact section ids where the answer can be found. If leaf ids
            are required then output them as well.
            Use the procedure name, policy and user's condition to determine the relevant section ids.
            If the procedure name doesnt exactly match with any sections, use your judgement and the context you 
            have to determine which section(s) to go to.
            The output should look like this - 
            S1
            S2
            and so on.
            If there are two consecutive sections with the same name,
            include both section ids. Include any relevant subsection ids as well.'''

prompt_2= '''You are a prior authorization expert. You know how to read medical policy guidelines
            and based on user input, extract useful and relevant medical guidelines
            and medical necessary criteria.
            You will be given text blocks from the medical policy document as context. You will also
            be given a procedure name provided by the user as well as the relevant policy and the user's diagnosis/condition.
            Answer the question using only the supplied policy context.
            Be complete but concise.
            Based on the mentioned procedure and the user's condition/diagnosis,
            you need to extract things such as medical necessity criteria,
            AND/OR logic between criteria, thresholds in criteria (some kind of criteria which
            can be represented with numbers and <,>,=. Like > 6 weeks), exceptions,
            documentation required.
            Do not extract irrelevant criteria.
            The output should contain:
            1. A list of medical necessity criteria (Do not miss out on any)
                Each item stated in the documentation section must be accompanied by:
               a. The medical necessity criterion
               b. The specific condition/category the criterion comes under (Can be None if not applicable)
               c. Logic (AND/OR logic for the criterion. If all of multiple conditions are required or some of multiple. Can be None)
               d. Threshold (Any numerical threshold associated with the criterion for which the document is needed.
                  Can be represented with numbers and <,>,=. Like > 6 weeks. Can be None.)
               e. Exception/Exclusion (Any exception regarding the criterion. Can be None.)
               f. Documentation required for the criterion
               g. Source (Briefly cite the source text relevant to the current criterion being discussed.)
            2. A list of non-indications (If none are present, do not create any)
            3. Important exceptions (If none are present, do not create any)

            Do not explain your reasoning.
            Do not repeat the question.
            Do not provide information not present in the context. 
            Do not miss out on a single criterion that could be important.
            
            The output must be a json in this format:

            {{"Query":
            {{"Condition":,
              "CPT":,
              "Procedure_name":}}
            }},
            "Payer":"Cigna",
            "Prior auth required":Yes/No/AddOn/Unsure,
            "Policy Name": ,
            "Referred Sections":,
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

            Make sure it can be parsed properly as a json from the string.'''

prompt_3 = '''You are an expert at submission of prior authorization requests. You will be given two things:
              1. patient data including diagnosis/condition,cpt,procedure,
                 symptoms, physician notes, lab/exam findings and more 
              2. medical necessity criteria and guidelines for the procedure under a certain medical policy
                Your goal is to review the medical necessity criteria and determine which criteria are met 
                based on the patient data.              
              
              The medical necessity guidelines input will have the schema:
            {{"Query":
            {{"Condition":,
                "CPT":,
                "Procedure_name":}}
            }},
            "Payer":"Cigna",
            "Prior auth required":Yes/No/AddOn/Unsure,
            "Policy Name": ,
            "Referred Sections":,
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
            You must simply add a field under each medical necessity criterion called result and assign a value
            as a dictionary {{"MET":"YES/NO","Reason":"","supporting_patient_evidence":[(NA if not applicable)]}}.
            Also add a field at the end of the dictionary for missing info. Let it be a list
            of missing evidence. Ensure not to alter any of the other fields.
            Based on the criterion add a final field at the end - "final_result":"" based on
            if the patient meets the required criteria for the procedure. Do this based on the criteria 
            and their logic as well as exceptions and patient data. Use only the provided context.
            It should take one of the following 5 values:
            "MET", "NOT MET", "UNKNOWN" (If ther patient might meet the criteria but some information is missing),
            "CONFLICT/REVIEW" (if there is conflicting evidence) and finally "NOT APPLICABLE" if the procedure is
            not applicable given the condition.
            Do not make up anything if unsure.
            Return final output such that the json can be parsed from the string.'''


agent1 = create_agent(
model=llm,
system_prompt = prompt_1
)
agent2 = create_agent(
model = llm,
system_prompt = prompt_2
)
agent3=create_agent(
    model=llm,
    system_prompt=prompt_3
)

question_id=0

docling_approach=False


input_1='''This is the structure tree -{}.
            This is the procedure name given by the user - {}.
            This is the condition given by the user - {}.
            '''

input_2='''These are the context blocks - {}. This is the procedure name
            provided by the user - {}. This is the user's condition - {}. This is the policy name - {}.
            The sections visited are - {}.'''

input_3='''This is the patient data - {}. These are the medical guidelines - {}.'''


def answer_question(input_details,context,cpt_data,blocks,sections,policy):


        procedure = cpt_data.get("CPT Code Description",None)
        cpt_code = cpt_data.get("CPT Code",None)
        condition=input_details.get("condition")
        #question = input(f"Ask question about procedure - {procedure} ({cpt_code}) for condition {condition}: ")
        question =f"{procedure} {condition}"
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
        response = agent1.invoke({"messages":[{"role":"user","content":input_1.format(context,procedure,condition)}]})
        usage_metadata=response.get("messages")[1].usage_metadata
        usage_metadata["call"]=1
        token_output["Call_1"]=usage_metadata
        total_usage = total_usage+usage_metadata["total_tokens"]
        with open(token_usage_txt,"a") as file:
            file.write(f"Query: {question}\n \nCall 1:\n")
            for item in usage_metadata:
                file.write(f"{item}: {usage_metadata[item]}\n")
            file.write("\n")
        section_ids=response.get("messages")[1].content
        print(section_ids)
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
        try:
            response_final = agent2.invoke({"messages":[{"role":"user","content":input_2.format(context_str,procedure,condition,policy,selected_sections)}]})
            usage_metadata=response_final.get("messages")[1].usage_metadata
            usage_metadata["call"]=2
            token_output["Call_2"]=usage_metadata
            total_usage = total_usage+usage_metadata["total_tokens"]
            token_output["Query_usage"]=total_usage
            token_usage_data.append(token_output)
            final_content=response_final.get("messages")[1].content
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
                output_file.write(final_content)

            with open('/home/boston/Projects/PDF_structure/pipeline/Cigna/output/groq_output.md','a') as md_output_file:
                md_output_file.write("Query: ")
                md_output_file.write(question)
                md_output_file.write("\n\n")
                md_output_file.write(section_ids)
                md_output_file.write("\n\n")
                md_output_file.write(final_content)
                md_output_file.write("\n\n")
            
            if evaluate_criteria:
                patient_data=input_details.get("patient_data")
                try:
                    response_check=agent3.invoke({"messages":[{"role":"user","content":input_3.format(patient_data,final_content)}]})
                    usage_metadata=response_check.get("messages")[1].usage_metadata
                    usage_metadata["call"]=3
                    token_output["Call_3"]=usage_metadata
                    total_usage = total_usage+usage_metadata["total_tokens"]
                    token_output["Query_usage"]=total_usage
                    token_usage_data.append(token_output)
                    final_content=response_check.get("messages")[1].content
                    with open(token_usage_json,"w") as file:
                        json.dump(token_usage_data,file,indent=4)
                    with open(token_usage_txt,"a") as file:
                        file.write(" \n")
                        file.write(f"Call 3:\n")
                        for item in usage_metadata:
                            file.write(f"{item}: {usage_metadata[item]}\n")
                        file.write("\n")
                        file.write(f"Query token usage: {total_usage}\n")
                        file.write(" \n")
                    return {
                        "output_message":final_content
                    }
                except Exception as e:
                    output_dict = {"error_message": f"Failed due to error - {e}"}
                    final_output_dict = json.dumps(output_dict)
                    return {"output_message":final_output_dict}
            else:
                return {
                        "output_message":final_content
                    }
        except Exception as e:
            output_dict = {"error_message": f"Failed due to error - {e}"}
            final_output_dict = json.dumps(output_dict)
            return {"output_message":final_output_dict}
        
        
        
       
