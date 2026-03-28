import json

new_nouns = [
    {"zh": "歌罗西", "ja": "コロサイ", "category": "地名"},
    {"zh": "以巴弗", "ja": "エパフラス", "category": "人名"},
    {"zh": "老底嘉", "ja": "ラオデキヤ", "category": "地名"},
    {"zh": "西古提人", "ja": "スクテヤ人", "category": "人名"},
    {"zh": "推基古", "ja": "テキコ", "category": "人名"},
    {"zh": "阿尼西母", "ja": "オネシモ", "category": "人名"},
    {"zh": "亚里达古", "ja": "アリスタルコ", "category": "人名"},
    {"zh": "巴拿巴", "ja": "バルナバ", "category": "人名"},
    {"zh": "马可", "ja": "マルコ", "category": "人名"},
    {"zh": "犹士都", "ja": "ユスト", "category": "人名"},
    {"zh": "希拉波立", "ja": "ヒエラポリス", "category": "地名"},
    {"zh": "路加", "ja": "ルカ", "category": "人名"},
    {"zh": "底马", "ja": "デマス", "category": "人名"},
    {"zh": "宁法", "ja": "ヌンパ", "category": "人名"},
    {"zh": "亚基布", "ja": "アルキポ", "category": "人名"},
    {"zh": "西拉", "ja": "シルワノ", "category": "人名"},
    {"zh": "帖撒罗尼迦", "ja": "テサロニケ", "category": "地名"},
    {"zh": "马其顿", "ja": "マケドニヤ", "category": "地名"},
    {"zh": "亚该亚", "ja": "アカヤ", "category": "地名"},
    {"zh": "腓立比", "ja": "ピリピ", "category": "地名"},
    {"zh": "雅典", "ja": "アテネ", "category": "地名"}
]

with open('nouns.json', 'r', encoding='utf-8') as f:
    nouns = json.load(f)

existing_zh = {item.get('ch', item.get('zh', '')) for item in nouns}
existing_ja = {item.get('ja', '') for item in nouns}

added = 0
for noun in new_nouns:
    if noun['zh'] not in existing_zh and noun['ja'] not in existing_ja:
        # Convert to ch to match old formatting maybe? I'll use zh as recent ones did
        nouns.append({
            "zh": noun["zh"],
            "ja": noun["ja"],
            "type": "Person" if noun["category"] == "人名" else "Place",
            "id": str(len(nouns) + 1)
        })
        existing_zh.add(noun['zh'])
        existing_ja.add(noun['ja'])
        added += 1
        print(f"Added: {noun['zh']} / {noun['ja']}")

with open('nouns.json', 'w', encoding='utf-8') as f:
    json.dump(nouns, f, ensure_ascii=False, indent=2)

print(f"Total added: {added}")
