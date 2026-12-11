#!/usr/bin/env python3
"""
Extract YouTube video transcript
Usage: ./extract-transcript.py VIDEO_ID_OR_URL [LANGUAGE_CODE]
"""

import argparse
import json
import re
import sys
import urllib.request
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

# Windows consoles default to a legacy codepage that cannot encode the emoji below,
# or non-Latin transcript text. Force UTF-8 so output never dies on encoding.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8', errors='replace')

# youtube-transcript-api 1.0 replaced the class methods get_transcript/list_transcripts
# with an instance API (fetch/list). Support both so the skill works on either version.
_IS_LEGACY_API = hasattr(YouTubeTranscriptApi, 'get_transcript')

def parse_video_id(value):
    """Accept a bare video ID or any common YouTube URL form"""
    if re.fullmatch(r'[A-Za-z0-9_-]{11}', value):
        return value
    parsed = urlparse(value)
    host = (parsed.hostname or '').lower()
    candidate = ''
    if parsed.scheme == 'https' and not parsed.username and not parsed.password:
        parts = parsed.path.strip('/').split('/')
        if host == 'youtu.be' and len(parts) == 1:
            candidate = parts[0]
        elif host in {'youtube.com', 'www.youtube.com', 'm.youtube.com'}:
            if parsed.path == '/watch':
                candidate = parse_qs(parsed.query).get('v', [''])[0]
            elif len(parts) == 2 and parts[0] in {'embed', 'shorts', 'live', 'v'}:
                candidate = parts[1]
    if re.fullmatch(r'[A-Za-z0-9_-]{11}', candidate):
        return candidate
    print("❌ Invalid video ID or HTTPS YouTube URL", file=sys.stderr)
    sys.exit(1)

def extract_transcript(video_id, language='en'):
    """Extract transcript from YouTube video"""
    try:
        # Try to get transcript in specified language with fallback to English
        languages = [language, 'en'] if language != 'en' else ['en']

        if _IS_LEGACY_API:
            transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=languages)
        else:
            transcript = YouTubeTranscriptApi().fetch(video_id, languages=languages).to_raw_data()

        # Combine all transcript segments
        full_text = " ".join([entry['text'] for entry in transcript])
        return full_text

    except TranscriptsDisabled:
        print(f"❌ Transcripts are disabled for video {video_id}", file=sys.stderr)
        sys.exit(1)
    except NoTranscriptFound:
        print(f"❌ No transcript found for video {video_id}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

def list_available_transcripts(video_id):
    """List all available transcripts for a video"""
    try:
        if _IS_LEGACY_API:
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        else:
            transcript_list = YouTubeTranscriptApi().list(video_id)
        print(f"✅ Available transcripts for {video_id}:")
        
        for transcript in transcript_list:
            generated = "[Auto-generated]" if transcript.is_generated else "[Manual]"
            translatable = "(translatable)" if transcript.is_translatable else ""
            print(f"  - {transcript.language} ({transcript.language_code}) {generated} {translatable}")
        
        return True
    except Exception as e:
        print(f"❌ Error listing transcripts: {e}", file=sys.stderr)
        return False

def format_timestamp(seconds):
    seconds = int(seconds)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

def extract_segments(video_id, language='en'):
    """Return raw segments [{'text','start','duration'}]. language='auto' prefers a manual
    transcript, then auto-generated, in any language."""
    try:
        if language == 'auto' and not _IS_LEGACY_API:
            tlist = list(YouTubeTranscriptApi().list(video_id))
            tlist.sort(key=lambda t: (t.is_generated, t.language_code != 'en'))
            return tlist[0].fetch().to_raw_data()
        languages = [language, 'en'] if language not in ('en', 'auto') else ['en']
        if _IS_LEGACY_API:
            return YouTubeTranscriptApi.get_transcript(video_id, languages=languages)
        return YouTubeTranscriptApi().fetch(video_id, languages=languages).to_raw_data()
    except TranscriptsDisabled:
        print(f"❌ Transcripts are disabled for video {video_id}", file=sys.stderr)
    except NoTranscriptFound:
        print(f"❌ No transcript found for video {video_id}", file=sys.stderr)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
    print("💡 No captions: paste a transcript manually or transcribe audio (yt-dlp + Whisper).", file=sys.stderr)
    sys.exit(1)

_NOISE = re.compile(r'\[(?:music|applause|laughter|♪+)\]|[♪]+', re.I)

def clean_segments(segments):
    """Drop caption noise tags and consecutive duplicate lines; keep start times."""
    out, prev = [], None
    for s in segments:
        text = ' '.join(_NOISE.sub(' ', s['text']).split())
        if text and text != prev:
            out.append({**s, 'text': text})
        prev = text
    return out

def chunked_text(segments, minutes):
    """Group timestamped lines into fixed-length time chunks with headers."""
    size = minutes * 60
    chunks = {}
    for s in segments:
        chunks.setdefault(int(s.get('start', 0)) // size, []).append(s)
    parts = []
    for idx in sorted(chunks):
        lo = format_timestamp(idx * size)
        hi = format_timestamp((idx + 1) * size)
        parts.append(f"=== CHUNK {idx + 1} [{lo}-{hi}] ===\n{timestamped_text(chunks[idx])}")
    return "\n\n".join(parts)

def timestamped_text(segments):
    return "\n".join(
        f"[{format_timestamp(s.get('start', 0))}] {' '.join(s['text'].split())}"
        for s in segments
    )

def fetch_metadata(video_id):
    """Title/channel via oEmbed. Duration and publish date are not available here."""
    url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
    meta = {"video_id": video_id, "url": f"https://www.youtube.com/watch?v={video_id}",
            "title": None, "channel": None, "duration": None, "published": None}
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.load(resp)
        meta["title"] = data.get("title")
        meta["channel"] = data.get("author_name")
    except Exception as e:
        print(f"⚠️ Metadata unavailable: {e}", file=sys.stderr)
    return meta

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract a YouTube transcript")
    parser.add_argument("video", help="Video ID or HTTPS YouTube URL")
    parser.add_argument("language", nargs="?", default="en", help="Preferred language code (default: en)")
    parser.add_argument("--list", action="store_true", help="List available transcripts")
    parser.add_argument("--timestamps", action="store_true", help="Output one [mm:ss] line per segment")
    parser.add_argument("--meta", action="store_true", help="Output metadata (title, channel, URL) as JSON")
    parser.add_argument("--clean", action="store_true", help="Remove [Music]/♪ noise and duplicate lines (implies segment mode)")
    parser.add_argument("--chunk", type=int, metavar="MIN", help="Group timestamped output into MIN-minute chunks")
    args = parser.parse_args()

    video_id = parse_video_id(args.video)

    if args.list:
        sys.exit(0 if list_available_transcripts(video_id) else 1)
    if args.meta:
        print(json.dumps(fetch_metadata(video_id), ensure_ascii=False, indent=2))
        sys.exit(0)

    if args.timestamps or args.clean or args.chunk:
        segs = extract_segments(video_id, args.language)
        if args.clean:
            segs = clean_segments(segs)
        print(chunked_text(segs, args.chunk) if args.chunk else timestamped_text(segs))
    else:
        print(extract_transcript(video_id, args.language))
