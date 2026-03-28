import json
import os

filepath = 'nouns.json'

with open(filepath, 'r', encoding='utf-8') as f:
    nouns = json.load(f)

for i, noun in enumerate(nouns):
    # Fix category keys
    if 'Type' in noun:
        noun['category'] = noun.pop('Type')
    if 'type' in noun:
        noun['category'] = noun.pop('type')
        
    # Translate category values
    cat = noun.get('category', '')
    if cat == 'Person' or cat == '人名':
        noun['category'] = '人名'
    elif cat == 'Place' or cat == '地名':
        noun['category'] = '地名'
    elif cat == 'Plant' or cat == '植物':
        noun['category'] = '植物'
    else:
        noun['category'] = 'その他'

    # Fix ja key
    if 'Japanese' in noun:
        noun['ja'] = noun.pop('Japanese')
        
    # Fix ch key
    if 'Chinese' in noun:
        noun['ch'] = noun.pop('Chinese')
    if 'zh' in noun:
        noun['ch'] = noun.pop('zh')

    # Fix lists to strings
    if 'ch' in noun and isinstance(noun['ch'], list):
        noun['ch'] = noun['ch'][0]
    if 'ja' in noun and isinstance(noun['ja'], list):
        noun['ja'] = noun['ja'][0]
        
    # Ensure ref
    if 'ref' not in noun:
        noun['ref'] = ""
        
    # Standardize id
    noun['id'] = i + 1

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(nouns, f, ensure_ascii=False, indent=2)

print("Standardized schema in nouns.json.")
