# usage: probe.sh V s|e time ...
V=$1; shift
while [ $# -gt 1 ]; do k=$1; t=$2; shift 2
  if [ $k = s ]; then a=$t; else a=$(python3 -c "print($t-3)"); fi
  ffmpeg -v error -y -ss $a -t 3 -i "$V" -vn -ac 1 -ar 16000 /tmp/claude-502/pq.wav
  whisper-cli -m ~/whisper_models/ggml-small.en.bin -f /tmp/claude-502/pq.wav -np -otxt -of /tmp/claude-502/pq >/dev/null 2>&1
  echo "$k $t: $(tr '\n' ' ' < /tmp/claude-502/pq.txt)"
done
