# RAG Evaluation System
A small Retrieval-Augmented Generation (RAG) application that retrieves
relevant information from PDF documents and generates answers using the
retrieved context. The project also provides a foundation for evaluating
retrieval and answer-generation performance.
## Features
- Load text from PDF documents.
- Split document text into smaller chunks.
- Convert chunks into vector embeddings using Sentence Transformers.
- Store and search embeddings with FAISS.
- Retrieve the most relevant chunks for a user question.
- Generate context-grounded answers using the Groq API.
- Evaluate retrieval and generation performance using a prepared
  question set.
- Test questions where the answer is available, partially available,
  unavailable, or conflicting across documents.
## Technology Stack
- Python
- Streamlit
- Sentence Transformers (all-MiniLM-L6-v2)
- FAISS
- PyPDF
- Groq API
- Pandas, NumPy, scikit-learn, Matplotlib
- python-dotenv
## Project Structure
RAG-Evaluation-System/
│
├── documents/                  # PDF documents used as the knowledge base
├── data/
│   └── evaluation_questions.json
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_chunking.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── generation.py
│   └── evaluation.py
│
├── app.py                       # Streamlit application
├── requirements.txt
├── .env                         # API key (do not commit)
├── .gitignore
└── README.md
## Prerequisites
- Python 3.10 or a compatible newer Python version.
- A Groq API key.
- Internet access when downloading the embedding model and calling the
  Groq API.
Installation and Setup
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/RAG-Evaluation-System.git
cd RAG-Evaluation-System
Replace YOUR_USERNAME with your GitHub username.
2. Create and activate a virtual environment
On Windows:
python -m venv venv
venv\\Scripts\\activate
3. Install dependencies
pip install -r requirements.txt
4. Add PDF documents
Place the PDF files that you want the system to search inside the
documents/ folder.

The application needs readable text in the PDFs. Scanned PDFs may
require OCR before their text can be extracted.
5. Configure the Groq API key
Create a file named .env in the project root and add:
GROQ_API_KEY=your_groq_api_key_here
Replace the example value with your own API key. Do not share the key or
commit the .env file to GitHub. If a key has been exposed, revoke it
and create a new one.

The generation module should load the key with python-dotenv and read
it using os.getenv("GROQ_API_KEY").
6. Run the application
From the project root, with the virtual environment activated:
streamlit run app.py
Streamlit will display a local URL in the terminal. Open that URL in
your browser.
How the System Works
1. Document loading: PDF files are read and their text is
   extracted.
2. Text chunking: Extracted text is divided into smaller chunks for
   retrieval.
3. Embedding generation: Each chunk is converted into a numerical
   vector using the Sentence Transformers model.
4. Index creation: FAISS stores the vectors and supports similarity
   search.
5. Retrieval: The user's question is embedded and the top-k most
   similar chunks are retrieved.
6. Answer generation: The retrieved text is sent as context to the
   Groq-hosted language model. The prompt instructs the model to answer
   from the context, identify missing information, and disclose
   conflicting information rather than inventing an answer.
Evaluation
## The evaluation component can assess the following areas:
## Retrieval evaluation
- Precision@K: Number of relevant retrieved documents divided by
  K.
- Recall@K: Number of relevant retrieved documents divided by the
  total number of relevant documents for that question.
- Mean Reciprocal Rank (MRR): Average reciprocal rank of the first
  relevant retrieved result.
For questions with no relevant answer documents, Recall is not
applicable; evaluate whether the system correctly identifies that the
answer is unavailable.
## Generation evaluation
- Faithfulness: Whether the generated answer is supported by the
  retrieved context.
- Context relevance: Whether the retrieved context is relevant to
  the question.
- Answer correctness: Whether the answer matches the
  expected/reference answer.
- Hallucination rate: Proportion of answer claims that are
  unsupported by the retrieved context.
## Question categories
The evaluation set should include questions where:
- The answer is available in the documents.
- The answer is only partially available.
- The answer is not available.
- The documents contain conflicting information.
When diagnosing failures, assess retrieval and generation separately. A
correct answer requires both relevant retrieval and a context-supported
generated response.
## Important Notes
- Run commands from the project root so that imports and document
  paths resolve correctly.
- Ensure the src/ directory contains an empty __init__.py file so
  it can be imported as a Python package.
- Keep .env, virtual-environment folders, and generated cache files
  out of version control.
- The Groq model identifier used in src/generation.py must be one
  currently supported by your Groq account. Check Groq's current model
  documentation if an API request returns a model-not-found error.
- The evaluation results depend on the quality of the reference
  answers and relevance labels in the evaluation dataset.
