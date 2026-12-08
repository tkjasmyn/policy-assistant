import os
import chromadb

client = chromadb.Client()
collection = client.create_collection(name='company_policies')

filenames = os.listdir('policies')

