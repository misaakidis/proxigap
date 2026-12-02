#!/bin/sh
cd /tmp/claude-1000/-home-marios-source-proxigap/bdb92aee-eea0-4217-99a9-5213949864b3/scratchpad/scan
while pgrep -f "^python3 scan.py" > /dev/null; do sleep 30; done
grep -E "^(97|113|193|241|337|401|577|673|769|881|1009|1153|1361|1553|1777|2081|2417|2753|3137|3617|4129|5393|7297|9521|12577|16369|21569|28081)$" primes.txt | xargs -P 7 -I{} sh -c "python3 scan_a.py {} 10000 20 150 4 >> results_a4.jsonl 2>>errors_a4.log"
