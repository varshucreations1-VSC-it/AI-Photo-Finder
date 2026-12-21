
import json


def generate_statistics(
    results_file="output/couple_results.json"
):
    with open(results_file, "r", encoding="utf-8") as file:
        results = json.load(file)

    bride_only = 0
    groom_only = 0
    both_found = 0

    for item in results:
        bride = item.get("bride_found", False)
        groom = item.get("groom_found", False)

        if bride and groom:
            both_found += 1
        elif bride:
            bride_only += 1
        elif groom:
            groom_only += 1

    total = len(results)

    print("\n===== COUPLE SEARCH STATISTICS =====")
    print(f"Total matching photographs: {total}")
    print(f"Bride only: {bride_only}")
    print(f"Groom only: {groom_only}")
    print(f"Both bride and groom: {both_found}")
    print("====================================")


if __name__ == "__main__":
    generate_statistics()
