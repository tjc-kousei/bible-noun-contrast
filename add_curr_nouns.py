import json

new_nouns = [
    {"zh": "亚当", "ja": "アダム", "type": "Person"},
    {"zh": "利百加", "ja": "リベカ", "type": "Person"},
    {"zh": "以扫", "ja": "エサウ", "type": "Person"},
    {"zh": "法老", "ja": "パロ", "type": "Person"},
    {"zh": "何西阿", "ja": "ホセア", "type": "Person"},
    {"zh": "巴力", "ja": "バアル", "type": "Person"},
    {"zh": "橄榄", "ja": "オリブ", "type": "Plant"},
    {"zh": "以利哩古", "ja": "イルリコ", "type": "Place"},
    {"zh": "西班牙", "ja": "イスパニヤ", "type": "Place"},
    {"zh": "非比", "ja": "フィベ", "type": "Person"},
    {"zh": "百基拉", "ja": "プリスカ", "type": "Person"},
    {"zh": "以拜尼土", "ja": "エパネト", "type": "Person"},
    {"zh": "安多尼古", "ja": "アンデロニコ", "type": "Person"},
    {"zh": "犹尼亚", "ja": "ユニアス", "type": "Person"},
    {"zh": "暗伯利", "ja": "アムプリアト", "type": "Person"},
    {"zh": "耳巴奴", "ja": "ウルバノ", "type": "Person"},
    {"zh": "士大古", "ja": "スタキス", "type": "Person"},
    {"zh": "亚比利", "ja": "アペレ", "type": "Person"},
    {"zh": "亚利多布", "ja": "アリストブロ", "type": "Person"},
    {"zh": "希罗天", "ja": "ヘロデオン", "type": "Person"},
    {"zh": "拿其数", "ja": "ナルキソ", "type": "Person"},
    {"zh": "土非拿", "ja": "ツルパナ", "type": "Person"},
    {"zh": "土富撒", "ja": "ツルポサ", "type": "Person"},
    {"zh": "彼息氏", "ja": "ペルシス", "type": "Person"},
    {"zh": "鲁孚", "ja": "ルポス", "type": "Person"},
    {"zh": "亚逊其土", "ja": "アスンクリト", "type": "Person"},
    {"zh": "弗勒干", "ja": "フレゴン", "type": "Person"},
    {"zh": "黑米", "ja": "ヘルメス", "type": "Person"},
    {"zh": "八罗巴", "ja": "パトロバ", "type": "Person"},
    {"zh": "黑马", "ja": "ヘルマス", "type": "Person"},
    {"zh": "非罗罗古", "ja": "ピロロゴ", "type": "Person"},
    {"zh": "犹利亚", "ja": "ユリヤ", "type": "Person"},
    {"zh": "尼利亚", "ja": "ネレオ", "type": "Person"},
    {"zh": "阿林巴", "ja": "オルンパ", "type": "Person"},
    {"zh": "路求", "ja": "ルキオ", "type": "Person"},
    {"zh": "所西巴德", "ja": "ソシパテロ", "type": "Person"},
    {"zh": "德丢", "ja": "テルテオ", "type": "Person"},
    {"zh": "以拉都", "ja": "エラスト", "type": "Person"},
    {"zh": "括土", "ja": "クワルト", "type": "Person"},
    {"zh": "革来", "ja": "クロエ", "type": "Person"},
    {"zh": "矶法", "ja": "ケパ", "type": "Person"},
    {"zh": "司提反", "ja": "ステパナ", "type": "Person"}
]

with open('nouns.json', 'r', encoding='utf-8') as f:
    nouns = json.load(f)

existing_zh = {n.get('zh', '') for n in nouns}
existing_ja = {n.get('ja', '') for n in nouns}

added_count = 0
for noun in new_nouns:
    if noun['zh'] not in existing_zh and noun['ja'] not in existing_ja:
        noun['id'] = str(len(nouns) + 1)
        nouns.append(noun)
        existing_zh.add(noun['zh'])
        existing_ja.add(noun['ja'])
        added_count += 1

with open('nouns.json', 'w', encoding='utf-8') as f:
    json.dump(nouns, f, ensure_ascii=False, indent=2)

print(f"Added {added_count} new nouns.")
