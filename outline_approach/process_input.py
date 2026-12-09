from outline_approach import extract_text,extract_headers,partition,process_UHC,process_Cigna

def main(input_path,payer):
    print("Started processing ")
    if payer == "Cigna":
        try:
            process_Cigna.main(input_path,payer)
        except:
            print("Processing failed")
            exit()
        print("Finished processing")

    elif payer=="UHC":
        try:
            process_UHC.main(input_path=input_path,payer=payer)
        except:
            print("Processing failed")
