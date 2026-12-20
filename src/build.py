import json, math, sys
sys.path.insert(0, "/home/user/eng")
from curriculum import WEEKS, PHASES

LISTEN = {
 1: ("BBC Learning English (Beginner) hoặc EnglishClass101", "https://www.youtube.com/results?search_query=english+for+beginners+"),
 2: ("VOA Learning English hoặc BBC 6 Minute English, bật phụ đề tiếng Anh", "https://www.youtube.com/results?search_query=VOA+learning+english+"),
 3: ("Podcast/TED-Ed có phụ đề tiếng Anh", "https://www.youtube.com/results?search_query=ted-ed+"),
 4: ("Tutorial thiết kế, Adobe, AI bằng tiếng Anh", "https://www.youtube.com/results?search_query=tutorial+"),
}
SEARCH = {1: "", 2: "", 3: "", 4: ""}

DAYTYPE = ["Phát âm + Từ vựng 1", "Ngữ pháp 1", "Phát âm + Từ vựng 2", "Ngữ pháp 2", "Từ vựng 3 + Viết", "Nghe + Nói với AI", "Ôn tập + Tự kiểm tra"]

def split3(words):
    n = len(words); a = math.ceil(n/3); b = math.ceil(2*n/3)
    return [words[:a], words[a:b], words[b:]]

days = []
for wi, w in enumerate(WEEKS):
    parts = split3(w["words"])
    topic_q = w["t"]
    for d in range(7):
        idx = wi*7 + d
        prev = []  # từ để ôn: các từ đã học trước đó trong tuần, hoặc tuần trước
        if d == 0: rv = "Ôn từ vựng tuần trước (Anki/flashcard)" if wi else "Làm quen: cài Anki hoặc dùng flashcard trên trang"
        else: rv = "Ôn lại từ vựng đã học trong tuần"
        if d in (0, 2, 4):
            k = {0:0, 2:1, 4:2}[d]
            words = parts[k]
            main = (f"Phát âm: {w['p']}" if d != 4 else f"Học {len(words)} từ mới chủ đề: {w['t']}")
            if d != 4: main += f". Học {len(words)} từ mới."
            steps = [rv, main, f"Shadowing: nghe và nhại {len(words)} từ mới, mỗi từ 3 lần (bấm nút loa)", f"Đặt 3–5 câu với từ mới" if d != 4 else f"Viết: {w['wr']}"]
            sum_ = f"{w['p']}" if d != 4 else f"Từ vựng + viết"
        elif d in (1, 3):
            g = w["g1"] if d == 1 else w["g2"]
            words = []
            steps = [rv, f"Ngữ pháp: {g['n']}", "Shadowing: đọc to các câu ví dụ, nhại theo 3 lần", "Đặt 5 câu của riêng bạn theo mẫu"]
            sum_ = g["n"]
        elif d == 5:
            words = []
            src = LISTEN[w["ph"]][0]
            steps = [rv, f"Nghe 1 video ngắn chủ đề “{w['t']}” ({src})", "Chọn 5 câu trong video và shadowing", f"Nói với AI (Claude/ChatGPT): {w['spk']}"]
            sum_ = "Nghe video + nói với AI"
        else:
            words = w["words"]
            steps = ["Lật flashcard toàn bộ từ của tuần", "Làm bài tự kiểm tra trên trang (đoán nghĩa)", "Đọc lại 2 điểm ngữ pháp và ví dụ", f"Ghi âm 1 phút: {w['spk']}"]
            sum_ = "Ôn tập tuần + tự kiểm tra"
        days.append(dict(i=idx, w=wi+1, d=d, type=DAYTYPE[d], sum=sum_, steps=steps, words=[x[0] for x in words]))

data = dict(phases=PHASES, weeks=[dict(n=i+1, **w) for i, w in enumerate(WEEKS)], days=days,
            listen={k: v[0] for k, v in LISTEN.items()})
json.dump(data, open("/home/user/eng/data.json", "w"), ensure_ascii=False)
print(len(days), sum(len(w["words"]) for w in WEEKS))
