import json
import os


def main():
    payer_companies=["UHC","Cigna"]
    path = "/home/boston/Projects/PDF_structure/pipeline"
    output_paths=[f"{path}/{i}/output_jsons/block_jsons" for i in payer_companies]
    input_paths=[f"{path}/{i}/input" for i in payer_companies]
    for id in range(len(input_paths)):
        input_path=input_paths[id]
        for item in os.listdir(input_path):
            full_path = os.path.join(input_path,item)
            print(full_path)

            with open(full_path,"r") as file:
                data = json.load(file)

            filename=data["origin"]["filename"]
            version=data["version"]
            output = {}
            counter = 0
            output["document"]={
                "id":1,
                "version":version,
                "filename":filename
            }
            blocks=[]
            references_found=False
            min_level=1000
            last_page=1
            for block in data["texts"]:
                if block["prov"][0]["page_no"]<last_page:
                    continue
                last_page=block["prov"][0]["page_no"]
                if block["label"]=="section_header":
                    temp={
                        "id":f"b{counter}",
                        "page":block["prov"][0]["page_no"],
                        "type":block["label"],
                        "text":block["text"],
                        "level":block["level"],
                        "bbox":[block["prov"][0]["bbox"][i] for i in block["prov"][0]["bbox"] if isinstance(block["prov"][0]["bbox"][i],float)],
                        "parent":block["parent"]["$ref"]
                    }
                    if block["level"]<min_level:
                        min_level=block["level"]
                elif block["label"]=="text":
                    temp={
                        "id":f"b{counter}",
                        "page":block["prov"][0]["page_no"],
                        "type":block["label"],
                        "text":block["text"],
                        "bbox":[block["prov"][0]["bbox"][i] for i in block["prov"][0]["bbox"] if isinstance(block["prov"][0]["bbox"][i],float)],
                        "parent":block["parent"]["$ref"]
                    }
                
                elif block["label"]=="list_item":
                    temp={
                        "id":f"b{counter}",
                        "page":block["prov"][0]["page_no"],
                        "type":block["label"],
                        "orig":block["orig"],
                        "text":block["text"],
                        "marker":block["marker"],
                        "bbox":[block["prov"][0]["bbox"][i] for i in block["prov"][0]["bbox"] if isinstance(block["prov"][0]["bbox"][i],float)],
                        "parent":block["parent"]["$ref"]
                    }
                else:
                    continue


                blocks.append(temp)
                counter=counter+1
            print(min_level)
            for block in blocks:
                if block["type"]=="section_header":
                    block["level"] = block["level"]-min_level+1        
            output["blocks"]=blocks

            id_name=item.split(".")[0].split("/")[-1].split("data_")[-1]
            with open(f"{output_paths[id]}/blocks_{id_name}.json","w") as blocks_file:
                json.dump(output,blocks_file,indent=4)

if __name__=="__main__":
    main()

'''          if not references_found:

                if block["text"][:10]=="References":
                    references_found=True'''