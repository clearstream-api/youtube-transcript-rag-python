#!/usr/bin/env python3
"""Extract cloud-IP-safe YouTube transcripts, chapters & RAG chunks in Python."""
import json
import os
import sys
import requests

ENDPOINT = "https://api.apify.com/v2/acts/clearstream~youtube-transcript-chapters-mcp/run-sync-get-dataset-items"

def extract_transcripts(urls, search_keywords=None, language="en", chunk_size=1200):
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN (free $5/mo at https://console.apify.com/settings/integrations)")
    payload = {
        "urls": urls,
        "language": language,
        "chunkSizeChars": chunk_size,
        "includeMarkdown": True,
    }
    if search_keywords:
        payload["searchKeywords"] = search_keywords
    resp = requests.post(
        ENDPOINT,
        params={"token": token},
        json=payload,
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    urls = sys.argv[1:] or ["https://www.youtube.com/watch?v=jNQXAC9IVRw"]
    items = extract_transcripts(urls)
    for item in items:
        print(f"Title: {item.get('title')} ({item.get('wordCount', 0)} words)")
        print(f"Chapters: {len(item.get('chapters') or [])} | RAG Chunks: {len(item.get('ragChunks') or [])}")
        print((item.get("fullText") or "")[:400], "...\n")
    with open("transcripts.json", "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)
    print("Saved full output to transcripts.json")
