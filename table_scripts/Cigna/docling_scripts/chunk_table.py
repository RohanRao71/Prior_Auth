import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter,CharacterTextSplitter,RecursiveCharacterTextSplitter
import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3].as_posix()  # project root

use_rec_splitter=False

loader = DirectoryLoader(
    "./Master_table_md",
    glob="**/*.md",
    loader_cls=TextLoader,
    loader_kwargs={"encoding":"utf-8"}
)

folder_docs = loader.load()

splitter = CharacterTextSplitter(separator="|\n")


doc_obj = folder_docs[0]
doc_text = doc_obj.page_content
#print((folder_docs))

chunked_result = splitter.split_text(doc_text)

print(len(chunked_result))
print(type(chunked_result[0]))

split_results=[]


if use_rec_splitter:
    '''sec_splitter = RecursiveCharacterTextSplitter(length_function=len,
                                                separator=["|\n|"])'''
    sec_splitter=CharacterTextSplitter(separator="\n")


    for i in chunked_result:

        rec_split=sec_splitter.split_text(i)
        
        for text in rec_split:
            split_results.append(text)

else:
    for i in chunked_result:
        start=0
        for j in range(len(i)-1):
            if i[j] == "|" and i[j + 1] == "\n":
                    new_chunk = i[start:j+1]
                    split_results.append(new_chunk)
                    start=j+2
        if start < len(i):
            split_results.append(i[start:])
        

print(len(split_results))

output_dict = {}

for i in range(len(split_results)):
    output_dict[str(i)] = {}


for i in output_dict:
    output_dict[i]["page_content"]=split_results[int(i)]

with open(f"{BASE_DIR}/table_scripts/chunked_table.json", "w", encoding="utf-8") as json_file:
    json.dump(output_dict,json_file,indent=4)