import json
import os

R_START="start_row_offset_idx"
R_END="end_row_offset_idx"
C_START="start_col_offset_idx"
C_END="end_col_offset_idx"

file_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/extracted_jsons/data_UHC_Master_Table.json"
output_path="/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/constructed_table/output.json"
with open(file=file_path,mode="r") as f:
    data = json.load(f)

tables_data=data["tables"]

all_tables = [table["data"] for table in tables_data]
output=[]
for item in tables_data:
    page_no=item["prov"][0]["page_no"]
    table=item["data"]
    table_cells=table["table_cells"]
    num_rows=table["num_rows"]
    num_cols=table["num_cols"]
    column_header_data=[]
    column_names=[]
    column_headers={}
    row_headers={}
    columns_ids=[]
    col_boundaries=[]
    row_boundaries=[]
    col_counter=0
    grid=[]
    for cell in table_cells:
        if cell["column_header"]:
            column_header_data.append(cell)
            columns_ids.append(col_counter)
            column_headers[str(col_counter)]={
                "col_id":col_counter,
                "col_name":cell["text"],
                "r_start":cell[R_START],
                "r_end":cell[R_END],
                "r_span":cell["row_span"],
                "c_start":cell[C_START],
                "c_end":cell[C_END],
                "c_span":cell["col_span"]
            }
            column_names.append(cell["text"])
            col_counter+=1
            col_boundaries.append((cell[C_START],cell[C_END]))
    row_counter=0
    if len(col_boundaries)==0:
        continue
    
    for cell in table_cells:
        if cell[C_START]==column_headers["0"]["c_start"] and cell[C_END] == column_headers["0"]["c_end"]:
            row_boundaries.append((cell[R_START],cell[R_END],str(row_counter)))
            row_headers[str(row_counter)]={
                "row_id":row_counter,
                "text":cell["text"],
                "r_start":cell[R_START],
                "r_end":cell[R_END]
            }
            row_counter+=1
    cell_id=0
    print(col_boundaries)
    print(row_boundaries)
    #print(bool(column_headers["0"]))
    for cell in table_cells:
        col_id=-1
        row_id=-1
        for col in column_headers:
            if cell[C_START]>=column_headers[col]["c_start"] and cell[C_END]<=column_headers[col]["c_end"]:
                col_id=col
        for row_b in range(len(row_boundaries)-1):
            if cell[R_START]>=row_boundaries[row_b][0] and cell[R_END]<=row_boundaries[row_b+1][0]:
                row_id=row_boundaries[row_b][2]
        if row_id==-1:
            row_id=row_boundaries[-1][-1]

        grid.append({
            "cell_id":cell_id,
            "text":cell["text"],
            "page":page_no,
            "bbox":cell["bbox"],
            "coords":(int(row_id),int(col_id))
        })
        cell_id=cell_id+1
    output.append(grid)


output.append(column_names)    

with open(output_path,"w") as f:
    json.dump(output,f,indent=4)
