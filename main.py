from agents import run_pipeline
import json
from datetime import datetime


def save_result(result: dict):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"result_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"\nРезультат сохранён в файл: {filename}")
    return filename


if __name__ == "__main__":
    brief = input("Введите бриф (или Enter для примера): ").strip()
    if not brief:
        brief = "Кофейня премиум-класса, уютная атмосфера, чашка капучино"

    result = run_pipeline(brief, variants=2, generate_texts=True)

    print("\n" + "=" * 60)
    print("ИТОГОВЫЙ РЕЗУЛЬТАТ")
    print("=" * 60)
    print(f"Бриф: {result['brief']}\n")

    for i, ev in enumerate(result["evaluations"]):
        print(f"Вариант {i+1}:")
        print(f"  Оценка:      {ev['score']}/10")
        print(f"  Стоимость:  {ev['image_cost']} ₽")
        print(f"  Картинка:   {ev['image_url']}")
        print()

    if result.get("ad_texts"):
        ad_result = result["ad_texts"].get("result", {})
        groups = ad_result.get("groups", [])
        print(f"Сгенерировано групп объявлений: {len(groups)}")
        if groups:
            print("Пример первой группы:")
            print(f"  Название: {groups[0].get('name')}")
            keywords = groups[0].get("keywords", [])[:5]
            for kw in keywords:
                print(f"  • {kw.get('phrase')}")

    save_result(result)