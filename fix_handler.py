
def read_python_file(uploaded_file):

    if uploaded_file is None:
        return None

    filename = uploaded_file.name.lower()

    if not filename.endswith(".py"):
        raise ValueError("Please upload a Python (.py) file.")

    content = uploaded_file.getvalue()

    if len(content) > 1024 * 1024:
        raise ValueError("File size must be less than 1 MB.")

    try:
        return content.decode("utf-8-sig")

    except UnicodeDecodeError:
        raise ValueError("Unable to read the file. Use UTF-8 encoding.")
