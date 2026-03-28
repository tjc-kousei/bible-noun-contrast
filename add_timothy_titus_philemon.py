import json

new_nouns = [
    {"zh": "罗以", "ja": "ロイス", "category": "人名"},
    {"zh": "友尼基", "ja": "ユニケ", "category": "人名"},
    {"zh": "亚细亚", "ja": "アジヤ", "category": "地名"},
    {"zh": "腓吉路", "ja": "フゲロ", "category": "人名"},
    {"zh": "黑摩其尼", "ja": "ヘルモゲネ", "category": "人名"},
    {"zh": "阿尼色弗", "ja": "オネシポロ", "category": "人名"},
    {"zh": "许米乃", "ja": "ヒメナオ", "category": "人名"},
    {"zh": "亚历山大", "ja": "アレキサンデル", "category": "人名"},
    {"zh": "腓理徒", "ja": "ピレト", "category": "人名"},
    {"zh": "雅尼", "ja": "ヤンネ", "category": "人名"},
    {"zh": "佯庇", "ja": "ヤンブレ", "category": "人名"},
    {"zh": "安提阿", "ja": "アンテオケ", "category": "地名"},
    {"zh": "以哥念", "ja": "イコニオム", "category": "地名"},
    {"zh": "路司得", "ja": "ルステラ", "category": "地名"},
    {"zh": "革勒士", "ja": "クレスケンス", "category": "人名"},
    {"zh": "加拉太", "ja": "ガラテヤ", "category": "地名"},
    {"zh": "挞马太", "ja": "ダルマテヤ", "category": "地名"},
    {"zh": "特罗亚", "ja": "トロアス", "category": "地名"},
    {"zh": "加布", "ja": "カルポ", "category": "人名"},
    {"zh": "百基拉", "ja": "プリスカ", "category": "人名"},
    {"zh": "亚居拉", "ja": "アクラ", "category": "人名"},
    {"zh": "以拉都", "ja": "エラスト", "category": "人名"},
    {"zh": "哥林多", "ja": "コリント", "category": "地名"},
    {"zh": "特罗非摩", "ja": "トロピモ", "category": "人名"},
    {"zh": "米利都", "ja": "ミレト", "category": "地名"},
    {"zh": "友布罗", "ja": "ユブロ", "category": "人名"},
    {"zh": "布田", "ja": "プデス", "category": "人名"},
    {"zh": "利奴", "ja": "リノス", "category": "人名"},
    {"zh": "革老底亚", "ja": "クラウデヤ", "category": "人名"},
    {"zh": "西纳", "ja": "ゼナス", "category": "人名"},
    {"zh": "亚波罗", "ja": "アポロ", "category": "人名"},
    {"zh": "亚提马", "ja": "アルテマス", "category": "人名"},
    {"zh": "尼哥波立", "ja": "ニコポリ", "category": "地名"},
    {"zh": "提多", "ja": "テトス", "category": "人名"},
    {"zh": "克里特", "ja": "クレテ", "category": "地名"},
    {"zh": "克里特人", "ja": "クレテ人", "category": "人名"},
    {"zh": "腓利门", "ja": "ピレモン", "category": "人名"},
    {"zh": "亚腓亚", "ja": "アピヤ", "category": "人名"}
]

with open('nouns.json', 'r', encoding='utf-8') as f:
    nouns = json.load(f)

existing_zh = {item.get('ch', item.get('zh', '')) for item in nouns}
existing_ja = {item.get('ja', '') for item in nouns}

added = 0
for noun in new_nouns:
    if noun['zh'] not in existing_zh and noun['ja'] not in existing_ja:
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
