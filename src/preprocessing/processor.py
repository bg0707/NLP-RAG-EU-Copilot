import json
import re
from pathlib import Path
from typing import List, Dict, Optional
import PyPDF2


class EURLexProcessor:
    """
    Process EUR-Lex PDFs into structured chunks with metadata.
    Pipeline: raw PDFs -> interim text files -> processed chunks (JSON)
    """
    
    def __init__(self, raw_dir="data/raw", interim_dir="data/interim", processed_dir="data/processed"):
        self.raw_dir = Path(raw_dir)
        self.interim_dir = Path(interim_dir)
        self.processed_dir = Path(processed_dir)
        
        # Create directories if they don't exist
        self.interim_dir.mkdir(exist_ok=True)
        self.processed_dir.mkdir(exist_ok=True)
    
    def extract_pdf_to_text(self, pdf_path: Path) -> str:
        """Extract text from a PDF file."""
        try:
            text = ""
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text
        except Exception as e:
            print(f"Error extracting {pdf_path}: {e}")
            return ""
    
    def extract_metadata_from_text(self, text: str, filename: str) -> Dict:
        """
        Extract metadata from EUR-Lex document text.
        Looks for common patterns in EUR-Lex documents.
        """
        metadata = {
            "document_type": "Unknown",
            "title": "Unknown",
            "year": "Unknown",
            "domain": "Unknown"
        }
        
        # Extract document type
        if re.search(r"REGULATION|Regulation", text[:2000]):
            metadata["document_type"] = "Regulation"
        elif re.search(r"DIRECTIVE|Directive", text[:2000]):
            metadata["document_type"] = "Directive"
        elif re.search(r"DECISION|Decision", text[:2000]):
            metadata["document_type"] = "Decision"
        elif re.search(r"TREATY|Treaty", text[:2000]):
            metadata["document_type"] = "Treaty"
        
        # Extract year from common EUR-Lex patterns
        year_match = re.search(r"(20\d{2})/(\d+)|EU\s+(20\d{2})", text[:2000])
        if year_match:
            metadata["year"] = year_match.group(1) or year_match.group(3)
        
        # Extract title (usually in first few lines)
        lines = text.split('\n')
        for i, line in enumerate(lines[:20]):
            if len(line.strip()) > 20 and not line.strip().startswith('Official'):
                metadata["title"] = line.strip()
                break
        
        # Infer domain from keywords
        text_lower = text[:5000].lower()
        if any(kw in text_lower for kw in ['gdpr', 'data protection', 'personal data', 'processing']):
            metadata["domain"] = "Data Protection"
        elif any(kw in text_lower for kw in ['consumer', 'buyer', 'seller', 'product safety']):
            metadata["domain"] = "Consumer Rights"
        elif any(kw in text_lower for kw in ['competition', 'antitrust', 'merger']):
            metadata["domain"] = "Competition Law"
        elif any(kw in text_lower for kw in ['employment', 'worker', 'labour']):
            metadata["domain"] = "Employment Law"
        elif any(kw in text_lower for kw in ['environment', 'climate', 'emission']):
            metadata["domain"] = "Environmental Law"
        elif any(kw in text_lower for kw in ['tax', 'vat', 'customs']):
            metadata["domain"] = "Tax Law"
        
        return metadata
    
    def chunk_by_articles(self, text: str, base_metadata: Dict) -> List[Dict]:
        """
        Split text into chunks by article.
        Each chunk contains an article with its metadata.
        """
        chunks = []
        
        # Pattern to detect articles (flexible to match various formats)
        article_pattern = r"(?:Article|ARTICLE|Art\.?)\s+(\d+[a-z]?)"
        
        # Split by articles
        article_matches = list(re.finditer(article_pattern, text))
        
        if not article_matches:
            # If no articles found, create chunks by paragraphs (fallback)
            return self.chunk_by_paragraphs(text, base_metadata)
        
        for i, match in enumerate(article_matches):
            article_num = match.group(1)
            start_pos = match.start()
            
            # Determine end position
            if i + 1 < len(article_matches):
                end_pos = article_matches[i + 1].start()
            else:
                end_pos = len(text)
            
            article_text = text[start_pos:end_pos].strip()
            
            # Only include chunks with substantial content
            if len(article_text) > 50:
                chunk = {
                    "article_text": article_text,
                    "article_number": article_num,
                    "document_type": base_metadata["document_type"],
                    "title": base_metadata["title"],
                    "year": base_metadata["year"],
                    "domain": base_metadata["domain"],
                    "chunk_id": f"{base_metadata['title'][:30]}_art_{article_num}"
                }
                chunks.append(chunk)
        
        return chunks
    
    def chunk_by_paragraphs(self, text: str, base_metadata: Dict, max_chunk_size: int = 1000) -> List[Dict]:
        """
        Fallback chunking method: split by paragraphs when articles aren't detected.
        """
        chunks = []
        paragraphs = text.split('\n\n')
        current_chunk = ""
        chunk_num = 1
        
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            if len(current_chunk) + len(para) < max_chunk_size:
                current_chunk += para + "\n\n"
            else:
                if current_chunk:
                    chunk = {
                        "article_text": current_chunk.strip(),
                        "article_number": f"chunk_{chunk_num}",
                        "document_type": base_metadata["document_type"],
                        "title": base_metadata["title"],
                        "year": base_metadata["year"],
                        "domain": base_metadata["domain"],
                        "chunk_id": f"{base_metadata['title'][:30]}_chunk_{chunk_num}"
                    }
                    chunks.append(chunk)
                    chunk_num += 1
                current_chunk = para + "\n\n"
        
        # Add final chunk
        if current_chunk:
            chunk = {
                "article_text": current_chunk.strip(),
                "article_number": f"chunk_{chunk_num}",
                "document_type": base_metadata["document_type"],
                "title": base_metadata["title"],
                "year": base_metadata["year"],
                "domain": base_metadata["domain"],
                "chunk_id": f"{base_metadata['title'][:30]}_chunk_{chunk_num}"
            }
            chunks.append(chunk)
        
        return chunks
    
    def process_single_pdf(self, pdf_path: Path) -> Optional[List[Dict]]:
        """Process a single PDF through the entire pipeline."""
        print(f"\nProcessing: {pdf_path.name}")
        
        # Step 1: Extract PDF to text
        text = self.extract_pdf_to_text(pdf_path)
        if not text:
            print(f"  Failed to extract text")
            return None
        print(f"  Extracted {len(text)} characters")
        
        # Step 2: Save to interim directory
        text_filename = pdf_path.stem + ".txt"
        text_path = self.interim_dir / text_filename
        with open(text_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"  Saved text to {text_path}")
        
        # Step 3: Extract metadata
        metadata = self.extract_metadata_from_text(text, pdf_path.stem)
        print(f"  Metadata: {metadata['document_type']} | {metadata['year']} | {metadata['domain']}")
        
        # Step 4: Create chunks
        chunks = self.chunk_by_articles(text, metadata)
        print(f"  Created {len(chunks)} chunks")
        
        # Step 5: Save chunks to processed directory
        chunks_filename = pdf_path.stem + "_chunks.json"
        chunks_path = self.processed_dir / chunks_filename
        with open(chunks_path, 'w', encoding='utf-8') as f:
            json.dump(chunks, f, indent=2, ensure_ascii=False)
        print(f"  Saved chunks to {chunks_path}")
        
        return chunks
    
    def process_all_pdfs(self):
        """Process all PDFs in the raw directory."""
        pdf_files = list(self.raw_dir.glob("*.pdf"))
        
        if not pdf_files:
            print(f"No PDF files found in {self.raw_dir}")
            return
        
        print(f"Found {len(pdf_files)} PDF files to process\n")
        print("=" * 60)
        
        all_chunks = []
        successful = 0
        
        for pdf_path in pdf_files:
            chunks = self.process_single_pdf(pdf_path)
            if chunks:
                all_chunks.extend(chunks)
                successful += 1
        
        print("\n" + "=" * 60)
        print(f"\nProcessing complete!")
        print(f"  Successfully processed: {successful}/{len(pdf_files)} files")
        print(f"  Total chunks created: {len(all_chunks)}")
        print(f"\nOutput locations:")
        print(f"  Text files: {self.interim_dir}")
        print(f"  Chunk files: {self.processed_dir}")
        
        # Save combined chunks
        combined_path = self.processed_dir / "all_chunks_combined.json"
        with open(combined_path, 'w', encoding='utf-8') as f:
            json.dump(all_chunks, f, indent=2, ensure_ascii=False)
        print(f"  Combined chunks: {combined_path}")


# Usage
if __name__ == "__main__":
    # Initialize processor
    processor = EURLexProcessor(
        raw_dir="data/raw",
        interim_dir="data/interim",
        processed_dir="data/processed"
    )
    
    # Process all PDFs
    processor.process_all_pdfs()