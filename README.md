# YouTube Transcript & RAG Chunks for Python (Cloud-IP Safe)

Extract timestamped YouTube transcripts, native chapters, keyword jump links, sponsor/email mentions, and LLM-ready RAG chunks from **AWS, GCP, Vercel, Fly.io, or Docker** without hitting `RequestBlocked` or `PoTokenRequired` (`exp=xpe`) empty-body errors.

Powered by [`clearstream/youtube-transcript-chapters-mcp`](https://apify.com/clearstream/youtube-transcript-chapters-mcp) (`256 MB` pure HTTP, `$2.49 / 1,000` transcripts, `$0` on videos without captions). A free Apify account includes **`$5/mo` free usage (~2,000 free transcripts/month, no credit card required)**.

## Quick Start (30 seconds)

```bash
pip install requests
export APIFY_TOKEN="your_free_apify_token"
python extract_transcripts.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

## Features
- **Works from cloud IPs (AWS/GCP/Vercel):** Uses a multi-client InnerTube cascade (`ANDROID -> IOS -> TVHTML5_SIMPLY_EMBEDDED_PLAYER -> Watch HTML`) with per-request session rotation.
- **Zero wasted spend:** Videos with disabled captions or errors are billed `$0.00`.
- **LLM & RAG ready:** Returns `fullText`, `markdown`, `chapters`, `ragChunks`, `keywordMatches` with exact `?t=` jump links, and `speakingRateWpm`.
- **Incremental channel monitoring:** Set `onlyNewItems: true` on scheduled runs to skip unchanged videos at `$0`.
- **Works with Claude / Cursor / MCP too:** See [`clearstream-mcp`](https://github.com/badisimo99/clearstream-mcp).

## LangChain / Vector DB Example
See [`langchain_rag_example.py`](./langchain_rag_example.py) for converting YouTube playlists directly into chunked RAG documents.

## Links
- Live Actor & Free Playground: https://apify.com/clearstream/youtube-transcript-chapters-mcp
- Full 20-API Clearstream Catalog: https://apify.com/clearstream
