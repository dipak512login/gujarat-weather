#!/bin/bash
# Reachability check only: one polite request per site, honest user agent, no retries.
UA="gujarathavaman.in reachability check (+https://gujarathavaman.in/about/)"
out=probe/results.md; echo "| Site | HTTP | Type | Size | Price words | PDF links | Title |" > $out; echo "|---|---|---|---|---|---|---|" >> $out
while IFS='|' read -r name url; do
  [ -z "$url" ] && continue
  r=$(curl -sS -L -m 25 -A "$UA" -o /tmp/b -w "%{http_code}|%{content_type}|%{size_download}" "$url" 2>/tmp/e) || r="ERR|$(head -c 80 /tmp/e | tr '|\n' '  ')|0"
  code=${r%%|*}; rest=${r#*|}; ctype=${rest%%|*}; size=${rest##*|}
  words=$(grep -o -i -E "ભાવ|bhav|market rate|daily rate|modal|જીરુ|જીરૂ|કપાસ|મગફળી|commodity|arrival" /tmp/b 2>/dev/null | wc -l)
  pdfs=$(grep -o -i -E 'href="[^"]*\.pdf' /tmp/b 2>/dev/null | wc -l)
  title=$(grep -o -i -E '<title>[^<]{0,80}' /tmp/b 2>/dev/null | head -1 | sed 's/<title>//I' | tr '|' ' ')
  echo "| $name | $code | ${ctype%%;*} | $size | $words | $pdfs | $title |" >> $out
done < probe/urls.txt
