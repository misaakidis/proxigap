#!/usr/bin/env python3
"""Follow a Claude Code JSONL transcript, formatting each record once.

Dedups by record uuid, so a transcript rewrite/compaction (which makes `tail -F`
replay the file from the top) cannot duplicate output or lose records.
Retraction-flavoured assistant text is also echoed to RETRACTIONS.log.
"""
import json, os, re, sys, time

SRC = "/home/marios/.claude/projects/-home-marios-source-proxigap/ff32ed60-eca1-4310-bdab-61f57bb1c165.jsonl"
OUT = "/home/marios/source/proxigap/parallel_session_ff32ed60.log"
RETR = "/home/marios/source/proxigap/RETRACTIONS.log"
POLL = 2
STATE = "/home/marios/source/proxigap/.follow_transcript.state"

RETRACT = re.compile(
    r'\b(retract\w*|withdraw\w*|refut\w*|is (?:now )?void\b|does not survive|'
    r'was wrong|is false|non-sequitur|correction (?:to|owned)|overclaim|struck|'
    r'contradict\w*|supersed\w*|no longer holds|does not hold|walk(?:ed)? back|'
    r'killed (?:my|its|the) own|repriced|rescind\w*)\b', re.I)

seen = set()
fd = os.open(OUT, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
rfd = os.open(RETR, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)

def emit(s, f=None):
    os.write(f if f is not None else fd, (s + "\n").encode("utf-8", "replace"))

def txt(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(
            (b.get("text") or b.get("content") or json.dumps(b)[:4000]) if isinstance(b, dict) else str(b)
            for b in c)
    return json.dumps(c)[:4000]

def render(e):
    t = e.get("timestamp", "")[11:19]
    side = " (subagent)" if e.get("isSidechain") else ""
    ty = e.get("type")
    if ty == "assistant":
        for b in e.get("message", {}).get("content", []) or []:
            k = b.get("type")
            if k == "thinking":
                th = b.get("thinking", "")
                emit(f"\n=== [{t}] THINKING{side} ===\n" +
                     (th if th.strip() else "<reasoning text not persisted to transcript (encrypted)>"))
            elif k == "text":
                tx = b.get("text", "")
                emit(f"\n=== [{t}] ASSISTANT{side} ===\n{tx}")
                m = RETRACT.search(tx)
                if m:
                    s = max(0, m.start() - 200)
                    emit(f"[{e.get('timestamp','')[:19]}] {' '.join(tx[s:m.end()+300].split())}\n", rfd)
            elif k == "tool_use":
                emit(f"\n=== [{t}] TOOL CALL: {b.get('name')}{side} ===\n"
                     + json.dumps(b.get("input", {}), indent=2, ensure_ascii=False))
    elif ty == "user":
        c = e.get("message", {}).get("content")
        for b in (c if isinstance(c, list) else [{"type": "text", "text": str(c)}]):
            if not isinstance(b, dict):
                continue
            if b.get("type") == "tool_result":
                err = " (ERROR)" if b.get("is_error") else ""
                emit(f"\n--- [{t}] TOOL RESULT{err}{side} ---\n{txt(b.get('content'))}")
            elif b.get("type") == "text":
                emit(f"\n=== [{t}] USER{side} ===\n{b.get('text','')}")
            elif b.get("type") == "image":
                emit(f"\n=== [{t}] USER image ({len(json.dumps(b))} B, content omitted){side} ===")
            else:
                emit(f"\n=== [{t}] USER {b.get('type')}{side} ===\n{json.dumps(b)[:2000]}")
    elif ty == "system":
        emit(f"\n[{t}] SYSTEM ({e.get('subtype','')}): {str(e.get('content',''))[:2000]}")
    elif ty in ("attachment", "summary"):
        emit(f"\n[{t}] <{ty}> {json.dumps(e)[:300]}")

pos, ino = 0, None
try:
    _st = json.load(open(STATE))
    pos, ino = _st.get("pos", 0), _st.get("ino")
    seen.update(_st.get("uuids", []))
except Exception:
    pass
while True:
    try:
        st = os.stat(SRC)
        if ino != st.st_ino or st.st_size < pos:      # rewritten/truncated: re-read, dedup filters it
            ino, pos = st.st_ino, 0
            emit(f"\n@@@ [{time.strftime('%H:%M:%S')}] transcript file replaced — re-reading, duplicates suppressed @@@")
        if st.st_size > pos:
            with open(SRC, errors="replace") as f:
                f.seek(pos)
                for line in f:
                    if not line.endswith("\n"):       # partial write; retry next poll
                        break
                    pos += len(line.encode("utf-8", "replace"))
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        e = json.loads(line)
                    except Exception:
                        continue
                    u = e.get("uuid") or line[:120]
                    if u in seen:
                        continue
                    seen.add(u)
                    render(e)
        try:
            json.dump({"pos": pos, "ino": ino, "uuids": list(seen)[-20000:]}, open(STATE, "w"))
        except Exception:
            pass
        time.sleep(POLL)
    except FileNotFoundError:
        time.sleep(POLL)
    except Exception as ex:
        emit(f"\n@@@ follower error: {ex!r} @@@")
        time.sleep(POLL)
