import camelot
import pandas as pd
from docx import Document

def extract_tables_from_pdf(filepath):
    """
    Extract tables from a PDF file using Camelot's lattice flavor which works on tables with lines.
    Returns a list of tables as list of dictionaries (records).
    """
    tables = camelot.read_pdf(filepath, pages='all', flavor='lattice')
    return [table.df.to_dict(orient='records') for table in tables]

def extract_tables_from_excel(filepath):
    """
    Read Excel file and extract data into a list of dictionaries using pandas.
    Assumes the whole sheet is one main table.
    """
    df = pd.read_excel(filepath)
    return df.to_dict(orient='records')

def extract_tables_from_word(filepath):
    """
    Extract tables from a Word document using python-docx.
    Returns list of tables where each table is a list of rows, and each row a list of cell texts.
    """
    doc = Document(filepath)
    all_tables = []
    for table in doc.tables:
        # Extract data row-wise for each table
        table_data = [[cell.text for cell in row.cells] for row in table.rows]
        all_tables.append(table_data)
    return all_tables

def extract_tables_from_txt(filepath):
    """
    Try to read a text file as a delimited table.
    First attempt using tab delimiter, fallback to comma.
    Returns table data as list of dictionaries.
    """
    try:
        df = pd.read_csv(filepath, delimiter='\t')
    except Exception:
        df = pd.read_csv(filepath, delimiter=',')
    return df.to_dict(orient='records')
