import os
import glob
from pathlib import Path
from dotenv import load_dotenv

# Database & AI Clients
from supabase import create_client, Client
from google import genai
from google.genai import types

# Docling & Transformers
from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker
from transformers import AutoTokenizer

# 1. Load environment variables using an absolute path
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# 2. Fetch and explicitly cast to string to resolve IDE type warnings
SUPABASE_URL = str(os.getenv("SUPABASE_URL", ""))
SUPABASE_SERVICE_KEY = str(os.getenv("SUPABASE_SERVICE_KEY", ""))
GEMINI_API_KEY = str(os.getenv("GEMINI_API_KEY", ""))

if not SUPABASE_URL or not SUPABASE_SERVICE_KEY or not GEMINI_API_KEY:
    raise ValueError("Missing environment variables. Check your .env file.")

# 3. Initialize Clients
supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
genai_client = genai.Client(api_key=GEMINI_API_KEY)

# 4. Setup Docling Converter & Hybrid Chunker
converter = DocumentConverter()
tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
chunker = HybridChunker(tokenizer=tokenizer, max_tokens=512, merge_peers=True)

def embed_text(text: str) -> list[float]:
    """Generates a 768-dimensional vector for a given string using Gemini."""
    response = genai_client.models.embed_content(
        model='gemini-embedding-001',
        contents=text,
        config=types.EmbedContentConfig(output_dimensionality=768)
    )
    if not response.embeddings or not response.embeddings[0].values:
        raise ValueError("Failed to generate embedding from Gemini API.")
    return response.embeddings[0].values

def process_and_upload(pdf_path: str):
    """Parses a PDF, chunks it using HybridChunker, embeds it, and uploads to Supabase."""
    file_name = Path(pdf_path).name
    print(f"\n📄 Processing: {file_name}...")
    
    # Check if document is already in the database to prevent duplicates
    existing = supabase.table("document_sections").select("id").eq("document_name", file_name).limit(1).execute()
    if len(existing.data) > 0:
        print(f"⏭️  Skipping {file_name} (Already indexed in Supabase).")
        return

    # A. Parse PDF using Docling
    print("   -> 🛠️ Parsing PDF layout...")
    conversion_result = converter.convert(pdf_path)
    dl_doc = conversion_result.document
    
    # B. Chunk Document
    print("   -> ✂️ Chunking text hierarchically (HybridChunker)...")
    chunks = list(chunker.chunk(dl_doc=dl_doc))
    
    # C. Embed & Prepare Database Records
    print(f"   -> 🧠 Generating embeddings for {len(chunks)} chunks...")
    records_to_insert = []
    
    for i, chunk in enumerate(chunks):
        # Contextualize preserves headings and document hierarchy in the text string
        text_content = chunker.contextualize(chunk=chunk).strip()
        if not text_content:
            continue
            
        # Safely extract page number and heading from Docling metadata
        page_num = None
        section_title = "General"
        
        if hasattr(chunk, 'meta') and chunk.meta:
            doc_items = getattr(chunk.meta, 'doc_items', None)
            if doc_items and doc_items[0].prov:
                page_num = doc_items[0].prov[0].page_no
                
            headings = getattr(chunk.meta, 'headings', None)
            if headings:
                section_title = headings[-1]
        
        # Get vector
        vector = embed_text(text_content)
        
        records_to_insert.append({
            "document_name": file_name,
            "section_title": section_title,
            "page_number": page_num,
            "content": text_content,
            "embedding": vector
        })
        
        if (i + 1) % 10 == 0:
            print(f"      Processed {i + 1}/{len(chunks)} chunks...")

    # D. Upload to Supabase
    if records_to_insert:
        print("   -> ☁️ Uploading to Supabase pgvector...")
        batch_size = 50
        for i in range(0, len(records_to_insert), batch_size):
            batch = records_to_insert[i : i + batch_size]
            supabase.table("document_sections").insert(batch).execute()
            
        print(f"✅ Successfully indexed {file_name}!")
    else:
        print(f"⚠️ No text found to extract in {file_name}.")

def main():
    data_dir = Path(__file__).parent / "data"
    pdf_files = glob.glob(f"{data_dir}/*.pdf")
    
    if not pdf_files:
        print(f"No PDFs found in {data_dir}. Drop some files there and run again.")
        return
        
    print(f"Found {len(pdf_files)} PDFs in data folder.")
    for pdf in pdf_files:
        process_and_upload(pdf)

if __name__ == "__main__":
    main()