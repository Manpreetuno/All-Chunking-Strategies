#Recursive Character Chunking
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "First Paragraph.\n\nSecond Paragraph with a long sentence. Third Part."

paragraphs = text.split("\n\n")

final_chunks = []
for p in paragraphs:
    if len(p) > 20:
        final_chunks.extend(p.split(". ")) 
    else:
        final_chunks.append(p)
print(final_chunks)



splitter = RecursiveCharacterTextSplitter(chunk_size=40, chunk_overlap=0)
chunks = splitter.split_text(text)
print(chunks)
