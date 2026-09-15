import tabula

# Read pdf into a list of DataFrame
input_path="/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/input/UHC_Master_Table.pdf"
#dfs = tabula.read_pdf("/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/input/UHC_Master_Table.pdf", pages='all')

# Read remote pdf into a list of DataFrame
#dfs2 = tabula.read_pdf("https://github.com/tabulapdf/tabula-java/raw/master/src/test/resources/technology/tabula/arabic.pdf")

# convert PDF into CSV
tabula.convert_into(input_path, "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/constructed_table/output.csv", output_format="csv", pages='all')

# convert all PDFs in a directory
#tabula.convert_into_by_batch("input_directory", output_format='csv', pages='all')