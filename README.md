# AmbedkarGPT-Intern-Task

Ambedkar Speech Q&A (LangChain + Chroma + Ollama)

A simple CLI Q&A system that loads a speech by Dr. B.R. Ambedkar, builds embeddings using ChromaDB, and answers questions using an Ollama LLM.

1. Setup
Create virtual environment
python -m venv venv
./venv/Scripts/activate        # Windows, for linux or Mac please refer internet

Install packages
pip install -r requirements.txt

Install Ollama model
ollama pull mistral

 2. Files

vector.py → loads speech, splits text, builds embeddings, stores vectors

main.py → CLI Q&A using vector retriever + Mistral model

Text for speech..txt → input text file

 3. Generate Vector Store

Run this once:

python vector.py


This will:
  Load the text
  Chunk it
  Generate embeddings
  Save ChromaDB in chrome_langchain_db/

4. Run the Q&A App
python main.py


Example:

Ask your question (q to quit): What is the main theme of the speech?


Quit:

q





Personal Observation and PS(for the assessor):

I will try to work on it and try to commit proper changes and updates. I am uploading this version in respect to deadline constraint. There is an issue with it reading the file. 
Hoping to hear for feedback on the prototype :)
