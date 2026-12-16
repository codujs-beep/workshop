#!/bin/bash
# 사용법: ./transcribe_ko.sh <오디오파일> [출력폴더]   (키는 스크립트 옆 env/.env 에서 읽음)
# 1) gpt-4o-transcribe 로 원어 전사  2) gpt-4.1 로 한국어 번역
set -euo pipefail
ENV_FILE="$(dirname "$0")/env/.env"
[ -f "$ENV_FILE" ] && { set -a; source "$ENV_FILE"; set +a; }
: "${OPENAI_API_KEY:?env/.env 에 OPENAI_API_KEY 를 넣으세요}"
[[ "$OPENAI_API_KEY" == sk-* ]] || { echo "env/.env 의 OPENAI_API_KEY 가 아직 placeholder 예요" >&2; exit 1; }
AUDIO="$1"; OUT="${2:-$(dirname "$AUDIO")}"

# shortcut: 25MB 넘는 파일은 API가 거부함, 긴 영상이면 ffmpeg로 분할 필요
curl -sS --fail-with-body https://api.openai.com/v1/audio/transcriptions \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -F model=gpt-4o-transcribe -F response_format=text \
  -F file=@"$AUDIO" > "$OUT/transcript_original.txt"
echo "원문 전사 완료: $OUT/transcript_original.txt"

python3 - "$OUT/transcript_original.txt" > "$OUT/transcript_ko.json.req" <<'PY'
import json, sys
text = open(sys.argv[1], encoding="utf-8").read()
print(json.dumps({"model": "gpt-4.1", "messages": [
  {"role": "system", "content": "다음 뉴스 전사문을 자연스러운 한국어 뉴스 문체로 빠짐없이 번역하라. 문단을 나누고, 번역문만 출력하라."},
  {"role": "user", "content": text}]}))
PY
curl -sS --fail-with-body https://api.openai.com/v1/chat/completions \
  -H "Authorization: Bearer $OPENAI_API_KEY" -H "Content-Type: application/json" \
  -d @"$OUT/transcript_ko.json.req" \
  | python3 -c "import json,sys;print(json.load(sys.stdin)['choices'][0]['message']['content'])" > "$OUT/transcript_ko.txt"
rm "$OUT/transcript_ko.json.req"
echo "한국어 번역 완료: $OUT/transcript_ko.txt"
