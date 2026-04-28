#Overlapping Chunking

from langchain_text_splitters import CharacterTextSplitter

text = "Python is great for AI. React Native is great for Mobile."
size = 20
overlap = 5

chunks = []
for i in range(0, len(text), size - overlap):
    chunks.append(text[i:i + size])
print(chunks)



splitter = CharacterTextSplitter(chunk_size=20, chunk_overlap=5, separator="")
chunks = splitter.split_text(text)
print(chunks)
