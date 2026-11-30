set -x
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "what happens if" "human body animation" "science explained" "how it works" "psychology" -o raw/trends_1.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "philosophy" "stoicism" "unsolved mysteries" "history map" "ancient civilizations" -o raw/trends_2.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "sci fi animation" "survival" "mini documentary" "animated story" "space" -o raw/trends_3.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "deep sea" "dinosaurs" "mythology" "horror story" "plane crash" -o raw/trends_4.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "military" "megaprojects" "economics explained" "heist" "medieval" -o raw/trends_5.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "geography" "bible stories" "animal facts" "moral story" "history for sleep" -o raw/trends_6.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "ai explained" "food history" "pov" "iceberg explained" "etymology" -o raw/trends_7.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "curiosidades" "e se" "história" "mistérios" "histórias animadas" --geo BR -o raw/trends_pt.json; sleep 40
python3 /home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/trends.py "curiosidades" "qué pasaría si" "historia" "misterios" "historias animadas" --geo MX -o raw/trends_es.json
