import json

with open('sample.json', 'r', encoding='utf-8') as f:
    raw_data = f.read()

data = json.loads(raw_data)

with open('cleaned_sample.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Cleaned {len(data)} records and saved to cleaned_sample.json")
