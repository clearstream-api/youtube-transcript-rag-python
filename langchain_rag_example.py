#!/usr/bin/env python3
"""Convert a YouTube playlist or channel into LLM/RAG-ready chunks with timestamp jump links."""
from extract_transcripts import extract_transcripts

def build_rag_documents(playlist_or_video_urls, keywords=None):
    results = extract_transcripts(playlist_or_video_urls, search_keywords=keywords)
    docs = []
    for video in results:
        if video.get("status") != "ok":
            continue
        for idx, chunk in enumerate(video.get("ragChunks") or []):
            text = chunk.get("text") if isinstance(chunk, dict) else str(chunk)
            start = chunk.get("startSeconds", 0) if isinstance(chunk, dict) else 0
            docs.append({
                "page_content": text,
                "metadata": {
                    "video_id": video.get("videoId"),
                    "title": video.get("title"),
                    "channel": video.get("channelName"),
                    "chunk_index": idx,
                    "source_url": f"https://www.youtube.com/watch?v={video.get('videoId')}&t={int(start)}s",
                },
            })
    return docs

if __name__ == "__main__":
    docs = build_rag_documents(["https://www.youtube.com/watch?v=jNQXAC9IVRw"])
    print(f"Built {len(docs)} RAG chunks ready for OpenAI / Pinecone / Chroma / Qdrant.")
