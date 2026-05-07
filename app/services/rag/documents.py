import json

with open("../data/data.json") as f:
    DATA = json.load(f)


def build_documents():

    docs = []

    for category, content in DATA.items():

        for key, value in content.items():

            if isinstance(value, list):
                text = f"{category} | {key}: " + " ".join(value)
            else:
                text = f"{category} | {key}: {value}"

            docs.append({
                "text": text,
                "category": category
            })

    return docs