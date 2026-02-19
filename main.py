from rag_chain import generate_retrieval_chain

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

chain = generate_retrieval_chain("sample.pdf")
query = "What is this document about?"
result = chain.run(query)

print("Answer:", result)
