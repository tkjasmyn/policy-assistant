import os
import chromadb

client = chromadb.PersistentClient(path='./chroma_db')
collection = client.create_collection(name='company_policies')

filenames = os.listdir('policies')
ids = []
documents = []
metadatas = []

for filename in filenames:
    if not filename.endswith('.md'):
        continue
    file_path = os.path.join('policies', filename)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    chunks = text.split('\n\n')
    for i, chunk in enumerate(chunks):
        if chunk.strip() == '':
            continue
        documents.append(chunk)
        ids.append(f'{filename}_{i}')
        metadatas.append({'source': filename})

    print(f'Ingested {filename}')
collection.add(documents=documents, metadatas=metadatas, ids=ids)
print('Successfully ingested all files into chromadb')