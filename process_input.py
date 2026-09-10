from pipeline import sections,blocks,mapping,add_path,units,merge,child_sections
#from table_scripts import camelot_test,clean_cpt_jsons

print("Starting processing\n")
blocks.main()
print("Extracted blocks\n")
sections.main()
print("Extracted sections\n")
mapping.main()
print("Mapped blocks to sections\n")
add_path.main()
print("Created section breadcrumbs\n")
units.main()
print("Identified child blocks for each section\n")
child_sections.main()
print("Identified child sections")
merge.main()
print("Merged blocks and sections jsons\n")

'''
camelot_test.main()
print("Extracted cpt code list\n")
clean_cpt_jsons.main()
print("Stored CPTs")
'''
print("Finished processing")