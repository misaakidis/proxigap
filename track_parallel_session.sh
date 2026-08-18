#!/bin/bash
# start|stop|status the tracking of parallel Claude session ff32ed60
SESS=ff32ed60-eca1-4310-bdab-61f57bb1c165
SRC=/home/marios/.claude/projects/-home-marios-source-proxigap/$SESS.jsonl
OUT=/home/marios/source/proxigap/parallel_session_ff32ed60.log
PIDF=/home/marios/source/proxigap/.tail_parallel_session.pid
DIR=/home/marios/source/proxigap

case "$1" in
  start)
    N=$(wc -l < "$SRC"); START=$(( N > 4 ? N-4 : 1 ))
    { echo; echo "###############################################################"
      echo "# TRACKING STARTED $(date -Is) — transcript from record $START; session outputs watched"
      echo "###############################################################"; } >> "$OUT"
    setsid nohup bash -c "tail -n +$START -F '$SRC' | python3 $DIR/tail_parallel_session.py >> '$OUT' 2>&1" </dev/null >/dev/null 2>&1 &
    setsid nohup python3 "$DIR/watch_session_outputs.py" </dev/null >/dev/null 2>&1 &
    sleep 2
    : > "$PIDF"
    for p in $(ps -eo pid=,cmd= | awk -v s="$SESS" '$0 ~ s && $2 == "tail" {print $1}'); do echo "$p" >> "$PIDF"; done
    ps -eo pid=,cmd= | awk -v d="$DIR" '$2 == "python3" && ($3 == d"/tail_parallel_session.py" || $3 == d"/watch_session_outputs.py") {print $1}' >> "$PIDF"
    sort -u "$PIDF" -o "$PIDF"
    echo "started: $(tr '\n' ' ' < "$PIDF")"
    ;;
  stop)
    while read -r p; do [ -n "$p" ] && kill "$p" 2>/dev/null; done < "$PIDF"
    sleep 1; echo "stopped"
    ;;
  status)
    ps -o pid,etime,cmd -p "$(tr '\n' ',' < "$PIDF" | sed 's/,$//')" 2>/dev/null | cut -c1-120 || echo "not running"
    ls -l "$OUT"
    ;;
esac
