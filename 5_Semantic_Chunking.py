#Semantic Chunking
from langchain_experimental.text_splitter import SemanticChunker

from langchain_openai import OpenAIEmbeddings

import numpy as np

sentences = ["I love AI.", "Machine learning is cool.", "Pizza is delicious."]

# Logic: Grouping related topics together
chunks = [[sentences[0], sentences[1]], [sentences[2]]] 
print(chunks)



embeddings = OpenAIEmbeddings(api_key=open("API_Key.txt").read().strip())
sentences  = ["AI is smart.", "Machine Learning is powerful.", "I love eating pizza at night."]
embeds     = embeddings.embed_documents(sentences)
chunks     = [sentences[0]]

for i in range(1, len(sentences)):
    sim = np.dot(embeds[i-1], embeds[i]) / (np.linalg.norm(embeds[i-1]) * np.linalg.norm(embeds[i]))
    chunks.append(sentences[i]) if sim < 0.85 else chunks.__setitem__(-1, chunks[-1] + " " + sentences[i])

print(chunks)
