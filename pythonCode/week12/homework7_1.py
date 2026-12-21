import requests
import re

url = input("Enter a Hugging Face model URL:").strip().rstrip("/")
model_id = url.replace("https://huggingface.co/", "")
url = url + "/raw/main/README.md"
markdown = requests.get(url).text


pattern = r"@(article|inproceedings|misc)\s*\{"
matches = list(re.finditer(pattern, markdown))
bibtex_answers = []

for match in matches:
    start = match.end()
    cnt = 1

    for i in range(start, len(markdown)):
        if markdown[i] == '{':
            cnt += 1
        elif markdown[i] == '}':
            cnt -= 1

        if cnt == 0:
            bibtex_answers.append(markdown[match.start():i+1])
            break


links = re.findall(r'https?://[^\s)"<>}]+', markdown)
link_answers = []
seen = set()

for link in links:
    link = link.rstrip(".,;")
    if link not in seen:
        seen.add(link)
        link_answers.append(link)


print("===== Model Card Results =====")
print(f"Model: {model_id}")
print(f"BibTeX entries: {len(bibtex_answers)}")

for i, entry in enumerate(bibtex_answers, 1):
    print(f"[{i}]")
    print(entry)

print(f"Unique HTTP(S) links: {len(link_answers)}")

for i, link in enumerate(link_answers, 1):
    print(f"{i}. {link}")