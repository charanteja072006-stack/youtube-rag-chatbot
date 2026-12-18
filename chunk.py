from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_transcript(transcript: list) -> list:

    text = " ".join(item["text"] for item in transcript)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    chunks = splitter.create_documents([text])

    return chunks