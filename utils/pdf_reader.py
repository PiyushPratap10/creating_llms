from PyPDF2 import PdfReader
import tiktoken

FILE_PATH = "books/the-three-musketeers-alejandro-dumas.pdf"
reader = PdfReader(FILE_PATH)

text =""
for page in reader.pages:
    text+=page.extract_text()

with open("data4.txt","w",encoding='utf-8') as f:
    f.write(text)

tokenizer = tiktoken.get_encoding('gpt2')
total_chars = len(text)
total_tokens = len(tokenizer.encode(text))

print("Characters:", total_chars)
print("Tokens:", total_tokens)