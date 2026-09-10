import json
with open("/home/boston/Projects/PDF_structure/output_jsons/merged_jsons/merged_ACDF.json","r") as f:
    data = json.load(f)

final_blocks=[]

selected_section = "S20"
sections=data["sections"]
blocks=data["blocks"]

section_lookup = {section["id"]:section for section in sections}
block_lookup = {block["id"]:block for block in blocks}

def find_child_blocks(selected_section):
    final_blocks.append(selected_section)
    for block in section_lookup[selected_section]["child_blocks"]:
        final_blocks.append(block)

    if len(section_lookup[selected_section]["child_sections"])==0:
        return
    for section in section_lookup[selected_section]["child_sections"]:
        find_child_blocks(selected_section=section)


find_child_blocks(selected_section=selected_section)

context_str=""

for item in final_blocks:
    if item[0]=="S":
        context_str+="\n"
        context_str+="#"*section_lookup[item]["level"]
        context_str+=" "+section_lookup[item]["title"]
        context_str+="\n"
    else:
        context_str+=block_lookup[item]["text"]+"\n"


print(final_blocks)

with open("test_output.md","w") as f:
    f.write(context_str)
#print(section_lookup[selected_section]["child_blocks"])
#print(section_lookup[selected_section]["child_sections"])

