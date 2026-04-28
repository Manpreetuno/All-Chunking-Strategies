#Fixed Chunking

from langchain_text_splitters import CharacterTextSplitter
text = "Artificial Intelligence is transforming the world. Large Language Models are at the center of this change."
chunk_size = 20

# Manual slicing
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
print(chunks)


# pip install langchain-text-splitters
# Using langchain-text-splitters
splitter = CharacterTextSplitter(chunk_size=20, chunk_overlap=0, separator="")
chunks = splitter.split_text(text)
print(chunks)



