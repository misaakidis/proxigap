#!/usr/bin/env python3
"""Watch /tmp/claude-1000/-home-marios-source-proxigap/<session>/{tasks,scratchpad}/*
and append every new byte to the unified tracking log.

Appends via a single os.write() per chunk on an O_APPEND fd, so it interleaves
record-by-record with the JSONL tail without corrupting it.
"""
import os, sys, time

ROOT = "/tmp/claude-1000/-home-marios-source-proxigap"
OUT  = "/home/marios/source/proxigap/parallel_session_ff32ed60.log"
SKIP = {"905e387b-e86d-4911-bbd3-faeb07b53f2c"}   # this tracking session itself
POLL = 5
CHUNK = 200_000
TRACKED = "ff32ed60-eca1-4310-bdab-61f57bb1c165"   # seed this one in full
BIN_EXT = (".pdf",".png",".jpg",".jpeg",".gif",".zip",".gz",".tar",".whl",
           ".so",".o",".bin",".pyc",".ttf",".woff",".woff2",".mp4",".ipynb")

def is_binary(path):
    if path.lower().endswith(BIN_EXT):
        return True
    try:
        with open(path, "rb") as fh:
            return b"\0" in fh.read(4096)
    except OSError:
        return True

fd = os.open(OUT, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)

def emit(s):
    os.write(fd, s.encode("utf-8", "replace"))

def walk():
    seen = []
    for sess in sorted(os.listdir(ROOT)):
        if sess in SKIP:
            continue
        base = os.path.join(ROOT, sess)
        if not os.path.isdir(base):
            continue
        for dirpath, _dirs, files in os.walk(base):
            for f in files:
                seen.append(os.path.join(dirpath, f))
    return seen

offsets = {}
first = True
while True:
    try:
        for p in walk():
            try:
                sz = os.path.getsize(p)
            except OSError:
                continue
            prev = offsets.get(p)
            if prev is None:
                if is_binary(p):
                    offsets[p] = -1
                    emit(f"\n@@@ [{time.strftime('%H:%M:%S')}] binary output, content omitted: {p} ({sz} B) @@@\n")
                    continue
                # other sessions: skip their backlog, report only new bytes from now on
                prev = 0 if TRACKED in p else sz
                offsets[p] = prev
                if sz == 0 or prev == sz:
                    continue
            if prev < 0:            # known binary
                continue
            if sz < prev:                      # truncated / rewritten
                emit(f"\n@@@ [{time.strftime('%H:%M:%S')}] FILE TRUNCATED: {p} @@@\n")
                prev = offsets[p] = 0
            if sz > prev:
                with open(p, "rb") as fh:
                    fh.seek(prev)
                    data = fh.read(CHUNK)
                offsets[p] = prev + len(data)
                tag = "SEEDED" if first else ("NEW" if prev == 0 else f"+{len(data)}B")
                emit(f"\n@@@ [{time.strftime('%H:%M:%S')}] SESSION OUTPUT {tag}: {p} @@@\n"
                     + data.decode("utf-8", "replace").rstrip("\n") + "\n")
        first = False
        time.sleep(POLL)
    except Exception as e:
        emit(f"\n@@@ watcher error: {e!r} @@@\n")
        time.sleep(POLL)
