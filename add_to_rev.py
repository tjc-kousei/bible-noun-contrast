import json
import os

filepath = 'nouns.json'

new_nouns = [
    # Hebrews
    {"category": "Person", "zh": ["埃及人"], "ja": ["エジプト人"]},
    {"category": "Person", "zh": ["喇合"], "ja": ["ラハブ"]},
    {"category": "Person", "zh": ["基甸"], "ja": ["ギデオン"]},
    {"category": "Person", "zh": ["巴拉"], "ja": ["バラク"]},
    {"category": "Person", "zh": ["参孙"], "ja": ["サムソン"]},
    {"category": "Person", "zh": ["耶弗他"], "ja": ["エフタ"]},
    {"category": "Person", "zh": ["大卫"], "ja": ["ダビデ"]},
    {"category": "Person", "zh": ["撒母耳"], "ja": ["サムエル"]},
    {"category": "Person", "zh": ["以扫"], "ja": ["エサウ"]},
    {"category": "Person", "zh": ["摩西"], "ja": ["モーセ"]},
    {"category": "Person", "zh": ["亚伯"], "ja": ["アベル"]},
    {"category": "Person", "zh": ["提摩太"], "ja": ["テモテ"]},
    {"category": "Place", "zh": ["耶利哥"], "ja": ["エリコ"]},
    {"category": "Place", "zh": ["锡安"], "ja": ["シオン"]},
    {"category": "Place", "zh": ["耶路撒冷"], "ja": ["エルサレム"]},
    {"category": "Place", "zh": ["意大利"], "ja": ["イタリヤ"]},
    # James
    {"category": "Person", "zh": ["雅各"], "ja": ["ヤコブ"]},
    {"category": "Person", "zh": ["亚伯拉罕"], "ja": ["アブラハム"]},
    {"category": "Person", "zh": ["以撒"], "ja": ["イサク"]},
    {"category": "Person", "zh": ["约伯"], "ja": ["ヨブ"]},
    {"category": "Person", "zh": ["以利亚"], "ja": ["エリヤ"]},
    # 1 Peter
    {"category": "Person", "zh": ["彼得"], "ja": ["ペテロ"]},
    {"category": "Person", "zh": ["撒拉"], "ja": ["サラ"]},
    {"category": "Person", "zh": ["挪亚"], "ja": ["ノア"]},
    {"category": "Person", "zh": ["西拉"], "ja": ["シルワノ"]}, 
    {"category": "Person", "zh": ["马可"], "ja": ["マルコ"]},
    {"category": "Place", "zh": ["本都"], "ja": ["ポント"]},
    {"category": "Place", "zh": ["加拉太"], "ja": ["ガラテヤ"]},
    {"category": "Place", "zh": ["加帕多家"], "ja": ["カパドキヤ"]},
    {"category": "Place", "zh": ["亚细亚"], "ja": ["アジヤ"]},
    {"category": "Place", "zh": ["庇推尼"], "ja": ["ビテニヤ"]},
    {"category": "Place", "zh": ["巴比伦"], "ja": ["バビロン"]},
    # 2 Peter
    {"category": "Person", "zh": ["西门彼得"], "ja": ["シメオン・ペテロ"]},
    {"category": "Person", "zh": ["罗得"], "ja": ["ロト"]},
    {"category": "Person", "zh": ["比珥"], "ja": ["ベオル"]},
    {"category": "Person", "zh": ["巴兰"], "ja": ["バラム"]},
    {"category": "Person", "zh": ["保罗"], "ja": ["パウロ"]},
    {"category": "Place", "zh": ["所多玛"], "ja": ["ソドム"]},
    {"category": "Place", "zh": ["蛾摩拉"], "ja": ["ゴモラ"]},
    # 1 John
    {"category": "Person", "zh": ["该隐"], "ja": ["カイン"]},
    # 3 John
    {"category": "Person", "zh": ["该犹"], "ja": ["ガイオ"]},
    {"category": "Person", "zh": ["丢特腓"], "ja": ["デオテレペス"]},
    {"category": "Person", "zh": ["低米丢"], "ja": ["デメテリオ"]},
    # Jude
    {"category": "Person", "zh": ["犹大"], "ja": ["ユダ"]},
    {"category": "Person", "zh": ["米迦勒"], "ja": ["ミカエル"]},
    {"category": "Person", "zh": ["可拉"], "ja": ["コラ"]},
    {"category": "Person", "zh": ["亚当"], "ja": ["アダム"]},
    {"category": "Person", "zh": ["以诺"], "ja": ["エノク"]},
    {"category": "Place", "zh": ["埃及"], "ja": ["エジプト"]},
    # Revelation
    {"category": "Person", "zh": ["约翰"], "ja": ["ヨハネ"]},
    {"category": "Person", "zh": ["尼哥拉"], "ja": ["ニコライ"]},
    {"category": "Person", "zh": ["安提帕"], "ja": ["アンテパス"]},
    {"category": "Person", "zh": ["巴勒"], "ja": ["バラク"]},
    {"category": "Person", "zh": ["以色列"], "ja": ["イスラエル"]},
    {"category": "Person", "zh": ["耶洗别"], "ja": ["イゼベル"]},
    {"category": "Person", "zh": ["亚巴顿"], "ja": ["アバドン"]},
    {"category": "Person", "zh": ["亚玻伦"], "ja": ["アポルオン"]},
    {"category": "Place", "zh": ["拔摩"], "ja": ["パトモス"]},
    {"category": "Place", "zh": ["以弗所"], "ja": ["エペソ"]},
    {"category": "Place", "zh": ["士每拿"], "ja": ["スミルナ"]},
    {"category": "Place", "zh": ["别迦摩"], "ja": ["ペルガモ"]},
    {"category": "Place", "zh": ["推雅推喇"], "ja": ["テアテラ"]},
    {"category": "Place", "zh": ["撒狄"], "ja": ["サルデス"]},
    {"category": "Place", "zh": ["非拉铁非"], "ja": ["ヒラデルヒヤ"]},
    {"category": "Place", "zh": ["老底嘉"], "ja": ["ラオデキヤ"]},
    {"category": "Place", "zh": ["幼发拉底"], "ja": ["ユウフラテ"]},
    {"category": "Place", "zh": ["哈米吉多顿"], "ja": ["ハルマゲドン"]},
]

with open(filepath, 'r', encoding='utf-8') as f:
    nouns = json.load(f)

# Normalize existing nouns
existing_zh = set()
existing_ja = set()

for noun in nouns:
    # Handle both 'ch' and 'zh'
    zh_list = noun.get('zh', [])
    if not zh_list:
        zh_list = noun.get('ch', [])
    ja_list = noun.get('ja', [])
    
    for zh in zh_list:
        existing_zh.add(zh)
    for ja in ja_list:
        existing_ja.add(ja)

added = 0
for new_n in new_nouns:
    cur_zh = new_n['zh'][0]
    cur_ja = new_n['ja'][0]
    
    if cur_zh not in existing_zh and cur_ja not in existing_ja:
        nouns.append(new_n)
        existing_zh.add(cur_zh)
        existing_ja.add(cur_ja)
        added += 1
        print(f"Added: {cur_zh} / {cur_ja}")
    else:
        print(f"Skipped (already exists): {cur_zh} / {cur_ja}")

print(f"Total existing nouns: {len(nouns) - added}")
print(f"Newly added nouns: {added}")
print(f"Total nouns after addition: {len(nouns)}")

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(nouns, f, ensure_ascii=False, indent=2)
