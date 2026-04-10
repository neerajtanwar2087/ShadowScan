import os

def save_results(results, filename):
    os.makedirs("output", exist_ok=True)
    path = f"output/{filename}.txt"

    with open(path, "w", encoding="utf-8") as f:
        for site, data in results.items():
            f.write(f"\n=== {site} ===\n")
            for link, text in data:
                f.write(f"{link}\n{text}\n\n")

    print(f"[+] Saved: {path}")
