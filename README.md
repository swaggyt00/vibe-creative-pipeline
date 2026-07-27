```markdown
# Vibe Creative Pipeline

Минимальный multi-agent пайплайн поверх Agent API Вайб-Маркетолога.

## Что делает

1. **Strategist** — превращает бриф в промпт для изображения и УТП
2. **Generator** — генерирует рекламные картинки через `z-image`
3. **Direct Tools** — создаёт тексты объявлений через `/direct/ads-generate`
4. **Critic** — оценивает результат

## Запуск

```bash
pip install -r requirements.txt
```

Создайте файл `.env`:

```
VIBE_API_TOKEN=ваш_токен
```

```bash
python main.py
```

## Стек

- Python
- Agent API Вайб-Маркетолога
- Простая multi-agent логика (Strategist → Generator → Critic)

## Автор

Максим Куницын  
Telegram: @swaggyt00
```