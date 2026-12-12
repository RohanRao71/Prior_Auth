from openai import OpenAI
from dotenv import load_dotenv
import os
import json 
import chromadb
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[0].as_posix()  # project root

load_dotenv()

#env variables

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
llm_provider = "openai"

EVALUATE_CRITERIA=False

if llm_provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )

elif llm_provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )
TESTING=False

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
            include both section ids. Include any relevant subsection ids as well.
            You may or may not be given a suggestion on sections to include. If not given,
            just proceed as normal. If given, you must include the section(s).'''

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

prompt_3 = '''You are a medical provider familiar with prior authorization and medical necessity
              guidelines. You will be given two things:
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
            Remember that it is better to allow an unclear case to proceed to prior authorization,i.e, conclude
            that they have met the criteria than to reject them or label them as unknown 
            as the procedure might be necessary and the insurance company can just reject the request
            if it does not meet the criteria. It is a lot worse to accidentally reject 
            (label as NOT MET or UNKNOWN) a patient who meets the criteria than to accept
            one who does not.
            Return final output such that the json can be parsed from the string.'''

prompt_4 = """You are an expert at reviewing and navigating medical policy documents. You will be given
              some medical guidelines for a certain policy/section as well as some patient data and your goal is
              to determine if the guidelines point to other sections or if they are complete. Your output will
              be fed to an agent which navigates the table of contents of a medicaly policy document to find the 
              right sections to go to given patient data. Your output must be structured in this form:
              
              {{
              "complete":"YES/NO",
              "agent_suggestion":"(Let agent know which section to include.)"}}

              Make sure it is a string that can be parsed as a json.
              """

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

agent4=create_agent(
    model=llm,
    system_prompt=prompt_4
)

question_id=0

docling_approach=False


input_1='''This is the structure tree -{}.
            This is the procedure name given by the user - {}.
            This is the condition given by the user - {}.
            This is the suggestion - {}.
            '''

input_2='''These are the context blocks - {}. This is the procedure name
            provided by the user - {}. This is the user's condition - {}. This is the policy name - {}.
            The sections visited are - {}.'''

input_3='''This is the patient data - {}. These are the medical guidelines - {}. This is the patient 
            documentation - {}.'''

input_4="These are the medical policy guidelines: {}. This is the patient_data - {}."

def get_sections(docling_approach,section_ids,section_lookup,selected_blocks,cpt_data,blocks_lookup):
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
                    page_lookup={block.get("page") for block in retrieved_blocks}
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
        return {"context":context_str,
                "selected_sections":selected_sections}
    


def answer_question(input_details,context,cpt_data,blocks,sections,policy):
        
        procedure = cpt_data.get("procedure",None)
        cpt=cpt_data.get("cpt")
        condition=input_details.get("Condition")
        patient_documentation=input_details.get("patient_documentation")
        patient_data=input_details.get("patient_data")
        if not patient_data:
            patient_data={
                "cpt":cpt,
                "procedure":procedure,
                "condition":condition
            }
        #question = input(f"Ask question about procedure - {procedure} ({cpt_code}) for condition {condition}: ")
        question =f"{procedure} {condition}"
        section_lookup = {section["id"]:section for section in sections}
        blocks_lookup = {block["id"]:block for block in blocks}
        token_usage_details=[]
        token_output={
            "Query":question,
            "Call_1":{},
            "Call_2":{}
        }
        suggestion=""
        total_usage=0
        doc_list_data = input_details.get("documents_list") or {"exists":False}
        context_str=""
        if doc_list_data.get("exists"):
            print("Doc_list")
            doc_data = doc_list_data.get("data")
            doc_tree = doc_list_data.get("tree")
            doc_response = agent1.invoke({"messages":[{"role":"user","content":input_1.format(doc_tree,procedure,condition,suggestion)}]})
            print(procedure,condition)
            print(doc_response.get("messages")[1].content)
            usage_metadata = doc_response.get("messages")[1].usage_metadata
            token_usage_details.append(usage_metadata)
            section_ids=doc_response.get("messages")[1].content
            doc_lookup = {service["id"]:service for service in doc_data}
            section_id = section_ids.splitlines()[0]
            selected_section = doc_lookup.get(section_id)
            context_str+=selected_section.get("Requirements")
            context_str+="\n"

        response = agent1.invoke({"messages":[{"role":"user","content":input_1.format(context,procedure,condition,suggestion)}]})
        usage_metadata=response.get("messages")[1].usage_metadata
        token_usage_details.append(usage_metadata)
        usage_metadata["call"]=1
        token_output["Call_1"]=usage_metadata
        total_usage = total_usage+usage_metadata["total_tokens"]
        section_ids=response.get("messages")[1].content
        print(section_ids)
        selected_blocks=[]
        found_sections = get_sections(docling_approach=docling_approach,section_ids=section_ids,section_lookup=section_lookup,
                                   selected_blocks=selected_blocks,cpt_data=cpt_data,blocks_lookup=blocks_lookup)
        temp_context_str=found_sections.get("context")
        selected_sections = found_sections.get("selected_sections")
        
        response_complete=agent4.invoke({"messages":[{"role":"user","content":input_4.format(temp_context_str,patient_data)}]})
        output_complete = response_complete.get("messages")[1].content
        usage_metadata = response_complete.get("messages")[1].usage_metadata
        token_usage_details.append(usage_metadata)
        output_dict=json.loads(output_complete)
        print(output_dict)
        if output_dict.get("complete")=="YES":
            context_str+=temp_context_str
            context_str+="\n"
            pass
        else:
            suggestion=output_dict.get("agent_suggestion")
            response = agent1.invoke({"messages":[{"role":"user","content":input_1.format(context,procedure,condition,suggestion)}]})
            usage_metadata = response.get("messages")[1].usage_metadata
            token_usage_details.append(usage_metadata)
            section_ids=response.get("messages")[1].content
            print(section_ids)
            selected_blocks=[]
            found_sections = get_sections(docling_approach=docling_approach,section_ids=section_ids,section_lookup=section_lookup,
                                        selected_blocks=selected_blocks,cpt_data=cpt_data,blocks_lookup=blocks_lookup)
            context_str+=found_sections.get("context")
            context_str+="\n"
            selected_sections = found_sections.get("selected_sections")

        try:
            response_final = agent2.invoke({"messages":[{"role":"user","content":input_2.format(context_str,procedure,condition,policy,selected_sections)}]})
            usage_metadata=response_final.get("messages")[1].usage_metadata
            token_usage_details.append(usage_metadata)
            usage_metadata["call"]=2
            token_output["Call_2"]=usage_metadata
            total_usage = total_usage+usage_metadata["total_tokens"]
            token_output["Query_usage"]=total_usage
            final_content=response_final.get("messages")[1].content

            os.makedirs(f"{BASE_DIR}/output",exist_ok=True)
            os.makedirs(f"{BASE_DIR}/token_usage",exist_ok=True)

            with open(f"{BASE_DIR}/output/context_blocks.txt", "w", encoding="utf-8") as f:
                f.write(context_str)
            
            with open(f"{BASE_DIR}/output/intermediate_output.md", "a", encoding="utf-8") as output_file:
                output_file.write("Query: ")
                output_file.write(question)
                output_file.write("\n\n")
                output_file.write(section_ids)
                output_file.write("\n\n")
                output_file.write(final_content)
                output_file.write("\n\n")
            try:
                with open(f"{BASE_DIR}/token_usage/usage.json", "r", encoding="utf-8") as f:
                    data = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                data=[]
            if EVALUATE_CRITERIA:
                try:
                    response_check=agent3.invoke({"messages":[{"role":"user","content":input_3.format(patient_data,final_content,patient_documentation)}]})
                    usage_metadata=response_check.get("messages")[1].usage_metadata
                    token_usage_details.append(usage_metadata)
                    usage_metadata["call"]=3
                    token_output["Call_3"]=usage_metadata
                    total_usage = total_usage+usage_metadata["total_tokens"]

                    final_content=response_check.get("messages")[1].content

                    with open(f"{BASE_DIR}/token_usage/usage.json", "w", encoding="utf-8") as f:
                        output_usage=[]
                        curr_call={}
                        token_count=0
                        call=1
                        calls=[]
                        for item in token_usage_details:
                            curr_call={
                                "call_no":call,
                                "details":item
                            }
                            calls.append(curr_call)
                            call+=1
                            token_count+=item.get("total_tokens")

                        output_usage.append({
                            "query":cpt,
                            "call_details":calls,
                            "query_token_usage":token_count
                        })

                        data.append(output_usage)
                        json.dump(data,f,indent = 4)

                    return {
                        "output_message":final_content
                    }
                except Exception as e:
                    output_dict = {"error_message": f"Failed due to error - {e}"}
                    final_output_dict = json.dumps(output_dict)
                    return {"output_message":final_output_dict}
            else:
                with open(f"{BASE_DIR}/token_usage/usage.json", "w", encoding="utf-8") as f:
                        output_usage=[]
                        curr_call={}
                        token_count=0
                        call=1
                        calls=[]
                        for item in token_usage_details:
                            curr_call={
                                "call_no":call,
                                "details":item
                            }
                            calls.append(curr_call)
                            call+=1
                            token_count+=item.get("total_tokens")

                        output_usage.append({
                            "query":cpt,
                            "call_details":calls,
                            "query_token_usage":token_count
                        })

                        data.append(output_usage)
                        json.dump(data,f,indent = 4)
                return {
                        "output_message":final_content
                    }
        except Exception as e:
            output_dict = {"error_message": f"Failed due to error - {e}"}
            final_output_dict = json.dumps(output_dict)
            return {"output_message":final_output_dict}
        
        
        
       
