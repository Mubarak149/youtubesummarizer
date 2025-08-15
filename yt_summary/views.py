import os
import re
import requests
from typing import List, Tuple
from abc import ABC, abstractmethod
import chromadb
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from youtube_transcript_api import YouTubeTranscriptApi
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain.embeddings.base import Embeddings
from langchain.schema import Document
from langchain.chains import RetrievalQA




# Global variable to store the vector store (in production, use a proper cache/database)
video_sessions = {}

def home(request):
    return render(request, 'index.html')

# Set your Groq API Key
os.environ["GROQ_API_KEY"] = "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"

class JinaAIEmbeddings(Embeddings):
    def __init__(self, api_key: str, model_name: str = "jina-embeddings-v3"):
        self.api_key = api_key
        self.model_name = model_name
        self.api_url = "https://api.jina.ai/v1/embeddings"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        payload = {
            "model": self.model_name,
            "task": "retrieval.passage",
            "input": texts
        }
        response = requests.post(self.api_url, headers=self.headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return [item["embedding"] for item in data["data"]]

    def embed_query(self, text: str) -> List[float]:
        payload = {
            "model": self.model_name,
            "task": "retrieval.query",
            "input": [text]
        }
        response = requests.post(self.api_url, headers=self.headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["data"][0]["embedding"]
    
def extract_video_id(youtube_url: str) -> str:
    """Extract YouTube video ID from any YouTube link."""
    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(pattern, youtube_url)
    return match.group(1) if match else youtube_url  # fallback if only ID is passed

def get_summary(request):
    if request.method == "POST":
        youtube_url = request.POST.get('youtube_url')
        video_id = extract_video_id(youtube_url)

        # Fetch transcript
        transcript_data = YouTubeTranscriptApi().fetch(video_id)
        transcript_text = " ".join([snippet.text for snippet in transcript_data])

        # Convert to LangChain Documents
        documents = [Document(page_content=transcript_text, metadata={"video_id": video_id})]

        # Split into chunks
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        docs = splitter.split_documents(documents)

        # Create embeddings & store in Chroma
        embeddings = JinaAIEmbeddings("jina_3a4c1fedd6754e93973a3c47137019a2EfKAuW8AOcMcQfxBpmkZ04_8n8fO")
        vectordb = Chroma.from_documents(docs, embeddings)
        
         # ✅ Store in global session dict
        video_sessions[video_id] = vectordb
        
        # Create retriever
        retriever = vectordb.as_retriever(search_kwargs={"k": 3})

        # Initialize Groq LLM
        llm = ChatGroq(model="llama3-8b-8192", temperature=0)

        # RAG chain - updated to use invoke() instead of run()
        qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
        summary = qa_chain.invoke({"query": "Summarize the transcript in concise bullet points."})

        return JsonResponse({
            'video_id': video_id,
            'summary': summary['result']
        })
        
def ask_question(request):

    if request.method == "POST":
        video_id = request.POST.get('video_id')
        question = request.POST.get('question')
        print(video_id)
        # Get the stored vectorstore (use cache/db in production)
        vectordb = video_sessions.get(video_id)
        if not vectordb:
            return JsonResponse({'error': 'Session expired'}, status=400)
            
        llm = ChatGroq(model="llama3-8b-8192", temperature=0)
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=vectordb.as_retriever(search_kwargs={"k": 3})
        )
        
        response = qa_chain.invoke({"query": question})
        return JsonResponse({'answer': response['result']})