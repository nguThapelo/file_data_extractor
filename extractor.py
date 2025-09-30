from pypdf import PdfReader
import pandas as pd
from docx import Document


def extract_tables_from_pdf(filepath):
    """
    Extract text from a PDF file using PyPDF.
    PyPDF does not natively extract tables.
    Returns list of page texts to be parsed further if needed.
    """
    reader = PdfReader(filepath)
    pages_text = []
    for page in reader.pages:
        pages_text.append(page.extract_text())
    return pages_text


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
