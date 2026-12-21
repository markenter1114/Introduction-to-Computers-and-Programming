
import requests
import re
from bs4 import BeautifulSoup


def extract_bibtex(markdown):
    pattern = r"@(article|inproceedings|misc)\s*\{"
    matches = list(re.finditer(pattern, markdown))
    answers = []

    for match in matches:
        start = match.end()
        cnt = 1

        for i in range(start, len(markdown)):
            if markdown[i] == '{':
                cnt += 1
            elif markdown[i] == '}':
                cnt -= 1

            if cnt == 0:
                answers.append(markdown[match.start():i+1])
                break

    return answers


def extract_links(markdown):
    links = re.findall(r'https?://[^\s)"<>}]+', markdown)
    answers = []
    seen = set()

    for link in links:
        link = link.rstrip(".,;")

        if link not in seen:
            seen.add(link)
            answers.append(link)

    return answers


def normalize(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def get_score(entry):
    score = 0
    reasons = []

    key = entry.split("{", 1)[1].split(",", 1)[0]
    title = re.search(r"title\s*=\s*\{([^}]*)\}", entry, re.I)

    text = key

    if title:
        text += title.group(1)

    text = normalize(text)

    if normalize(model_name) in text:
        score += 100
        reasons.append("Full model name matches")

    elif normalize(model_family) in text:
        score += 50
        reasons.append("Model family matches")

    if raw_url in citations[entry]:
        score += 10
        reasons.append("Found in the Model Card")

    if not reasons:
        reasons.append("No direct model name match")

    return score, "; ".join(reasons)



url = input("Enter a Hugging Face model URL:\n").strip().rstrip("/")
model_id = url.replace("https://huggingface.co/", "")
model_name = model_id.split("/")[-1]

model_family = re.sub(r"-\d+(\.\d+)?B.*$", "", model_name, flags=re.I)

raw_url = url + "/raw/main/README.md"
response = requests.get(raw_url)
markdown = response.text

links = extract_links(markdown)
citations = {}


for entry in extract_bibtex(markdown):
    citations[entry] = [raw_url]



cnt = 0
attempted = 0

for link in links:
    if attempted == 5:
        break

    if link.endswith((".pdf", ".png", ".jpg", ".svg", ".zip")):
        continue

    if "img.shields.io" in link:
        continue

    attempted += 1

    try:
        response = requests.get(link, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        continue

    content_type = response.headers.get("Content-Type", "")

    if "text/html" in content_type:
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text()

    elif "text/markdown" in content_type:
        text = response.text

    elif "text/plain" in content_type and link.endswith(".md"):
        text = response.text

    else:
        continue

    cnt += 1

    for entry in extract_bibtex(text):
        if entry not in citations:
            citations[entry] = [link]

        elif link not in citations[entry]:
            citations[entry].append(link)


scores = {}
reasons = {}

for entry in citations:
    scores[entry], reasons[entry] = get_score(entry)


generated = None

if not any(score >= 50 for score in scores.values()):
    generated = (
        f"@misc{{{model_name},\n"
        f"    title = {{{model_id}}},\n"
        f"    url = {{{url}}}\n"
        f"}}"
    )

    citations[generated] = [url]
    scores[generated] = 200
    reasons[generated] = "Generated from repository information"


ranked = sorted(
    citations,
    key=lambda entry: scores[entry],
    reverse=True
)


print("===== Citation Results =====")
print(f"Model: {model_id}")
print(f"Linked pages attempted: {attempted}")
print(f"Unique BibTeX entries: {len(ranked)}")

for i, entry in enumerate(ranked, 1):
    print(f"{i}. {entry}")

    if entry == generated:
        print("Origin: Generated")

    elif raw_url in citations[entry]:
        print("Origin: Model Card")

    else:
        print("Origin: Linked Page")

    for source in citations[entry]:
        print(f"Source: {source}")

    print(f"Reason: {reasons[entry]}")
    print("\n")

print("Generated fallback:", "Yes" if generated else "No")


# Save citations
with open("citations.bib", "w") as f:
    for entry in ranked:
        f.write(entry + "\n")

print("Saved to: citations.bib")
