# pdf => markdown

from docling.document_converter import DocumentConverter
import streamlit as st

# from pathlib import Path




convertor = DocumentConverter()

def convertor_text_markdown(file,output_dir):
    """
    PDF text to Markdown 
    """
    # total_start = time.perf_counter() // time if needed ⚠️⚠️

    try:
        result = convertor.convert(file)
        save_path = output_dir / f"{file.stem}.md"

        result.document.save_as_markdown(save_path)
        # print('content has been extracted time for chunking')
        return result.document.export_to_markdown
    
    except FileNotFoundError:
        return "The file does not exist. Upload again"
    except Exception as e:
        print(f"Error {e}")
        return f"ERROR {e}"


    # finally:
    #     return "Execution finished"







    

