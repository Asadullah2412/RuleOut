# pdf => markdown

from docling.document_converter import DocumentConverter,PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions,TableStructureOptions,TableFormerMode
import streamlit as st
from pathlib import Path
import pymupdf4llm

# from pathlib import Path

pipeline_options = PdfPipelineOptions(
    do_ocr=False,
    do_table_structure=True,
    table_structure_options=TableStructureOptions(mode=TableFormerMode.FAST),
    generate_page_images=False,
    generate_picture_images=False,
)


# convertor = DocumentConverter()


convertor = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }
)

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
        return result.document.export_to_markdown()
    
    except FileNotFoundError:
        return "The file does not exist. Upload again"
    except Exception as e:
        print(f"Error {e}")
        return f"ERROR {e}"



def pymupdf_to_markdown(file,output_path):

    file_path = Path(file)
    out_dir = Path(output_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    out_dir.mkdir(parents=True,exist_ok=True)
    save_path = save_path = out_dir / f"{file.stem}.md"

    md_text = pymupdf4llm.to_markdown(str(file_path),
                                      use_ocr = False,
                                      detect_bg_color =False,
                                      ignore_graphics =True,
                                      table_strategy = None,
                                      show_progress = False
                                      )

    save_path.write_text(md_text,encoding="utf-8")

    return md_text



    

