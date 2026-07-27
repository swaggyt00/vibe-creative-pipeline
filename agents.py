from api_client import generate_image, generate_ad_texts


def strategist(brief: str) -> dict:
    image_prompt = f"""Рекламное изображение в премиальном стиле.
Тема: {brief}.
Стиль: современный, чистый, привлекательный, высокая детализация, профессиональная рекламная фотография.
Композиция: центральный объект, приятное освещение, без лишнего текста на изображении."""

    utp = f"Премиальный продукт/услуга: {brief}. Высокое качество, атмосфера, внимание к деталям."

    return {
        "image_prompt": image_prompt.strip(),
        "utp": utp
    }


def critic(image_result: dict, ad_texts: dict | None = None) -> dict:
    score = 6
    comments = []

    if image_result.get("url"):
        score += 2
        comments.append("Картинка успешно сгенерирована")
    else:
        comments.append("Нет ссылки на картинку")
        score -= 2

    if image_result.get("cost", 10) <= 2:
        score += 1
        comments.append("Низкая стоимость генерации")

    if ad_texts:
        result = ad_texts.get("result") or {}
        groups = result.get("groups") or []
        if groups:
            score += 1
            comments.append("Тексты объявлений сгенерированы")
        else:
            comments.append("Тексты объявлений пустые")

    score = max(1, min(score, 10))

    return {
        "score": score,
        "comments": comments,
        "image_url": image_result.get("url"),
        "image_cost": image_result.get("cost"),
        "ad_texts": ad_texts
    }


def run_pipeline(brief: str, variants: int = 2, generate_texts: bool = True) -> dict:
    print(f"\n=== Бриф: {brief} ===\n")

    print("🧠 Strategist работает...")
    strategy = strategist(brief)
    print("Промпт и УТП готовы\n")

    image_results = []

    for i in range(variants):
        print(f"🎨 Generator создаёт картинку {i+1}...")
        try:
            img = generate_image(strategy["image_prompt"])
            print(f"  ✓ Готово | {img['cost']} ₽")
            image_results.append(img)
        except Exception as e:
            print(f"  ✗ Ошибка: {e}")

    ad_texts = None
    if generate_texts:
        print("\n📝 Генерируем тексты объявлений через Direct API...")
        try:
            ad_texts = generate_ad_texts(utp=strategy["utp"])
            print("  ✓ Тексты получены")
        except Exception as e:
            print(f"  ✗ Не удалось сгенерировать тексты: {e}")

    print("\n🔍 Critic оценивает результаты...")
    evaluations = []
    for i, img in enumerate(image_results):
        evaluation = critic(img, ad_texts if i == 0 else None)
        evaluations.append(evaluation)
        print(f"  Вариант {i+1}: {evaluation['score']}/10 — {', '.join(evaluation['comments'])}")

    return {
        "brief": brief,
        "strategy": strategy,
        "images": image_results,
        "ad_texts": ad_texts,
        "evaluations": evaluations
    }