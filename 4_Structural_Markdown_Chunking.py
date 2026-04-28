#Structural/Markdown Chunking
from langchain_text_splitters import MarkdownHeaderTextSplitter

md_text = "# Title\nContent here.\n## Subtitle\nMore data."

sections = [section for section in md_text.split("#") if section]
print(sections)



headers_to_split_on = [("#", "Header 1"), ("##", "Header 2")]
splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
chunks = splitter.split_text(md_text)
print(chunks)
for chunk in chunks:
    print(f"Content: {chunk.page_content} | Metadata: {chunk.metadata}")

