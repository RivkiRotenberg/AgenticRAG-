from llama_index.core import SimpleDirectoryReader

def load_md_files(directory:str,tool_name:str):
    """
    טוענת את כל קבצי ה-md מהתיקייה.
    tool_name = שם הכלי (למשל 'cursor', 'openai')
    מחזירה רשימה של Documents עם metadata.
    """
    reader = SimpleDirectoryReader(
        input_dir = directory,
        required_exts = [".md"],
        recursive = True
    )
    docs = reader.load_data()

    # הוספת metadata לכל מסמך
    for doc in docs:
        doc.metadata["tool"]=tool_name
        doc.metadata["source"]=doc.metadata.get("file_name","unknown")

    return docs
