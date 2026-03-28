import json
import os

filepath = 'nouns.json'

with open(filepath, 'r', encoding='utf-8') as f:
    nouns = json.load(f)

for i, noun in enumerate(nouns):
    # Fix category
    if noun.get('category') == 'Person':
        noun['category'] = '人名'
    elif noun.get('category') == 'Place':
        noun['category'] = '地名'
    
    # Fix zh -> ch
    if 'zh' in noun:
        val = noun.pop('zh')
        if not noun.get('ch'):
            noun['ch'] = val
            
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
