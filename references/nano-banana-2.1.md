# Nano Banana 2.1 и Nano Banana 3

Обновлено 14 декабря 2026. Источники Google — [карточка 2.1](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1), [карточка 3](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3), [генерация и правка](https://ai.google.dev/gemini-api/docs/image-generation).

## Какой вариант выбрать

| Задача | Модель | Что проверить |
|---|---|---|
| Серия кадров с одним героем, подписи, быстрые правки | `gemini-nano-banana-2.1` | 1K по умолчанию, 2K или 4K. 512px отсутствует |
| Альфа, маски, разбор по слоям, 8K | `gemini-nano-banana-3` | 1K, 2K, 4K, 8K. Сверь режим в конкретном интерфейсе |
| Сохранение старого проекта | `gemini-3.1-flash-image` (Nano Banana 2) либо `gemini-3-pro-image` ([Nano Banana Pro](nano-banana-pro.md)) | Зафиксируй исходную модель. У Pro другие квоты на роли |

Название «Nano Banana 3» не означает Gemini 3 Pro Image. Не угадывай ID по номеру. Параметры ниже относятся к Gemini API. Для плагина сначала прочитай его доступную схему.

## Как собрать сцену

У 2.1 и 3 общий предел 14 изображений, в том числе до 10 предметных и до 4 персонажных референсов. Считай картинки, включая повторные ракурсы одного героя. Не переносить квоты Pro «6 предметов, 5 лиц». Сначала перечисли вложения по фактическому порядку, сообщи, откуда берём лицо, позу, одежду и фон. Отдельно назови признаки, которые нельзя смешивать.

Пример для двух приложенных изображений — “Use image 1 for the courier’s face and hair only. Use image 2 for the rooftop geometry and camera height. Keep both brass hairpins on her left temple. Show a waist-up profile facing right at blue hour. Leave the upper third clear. No captions.”

Для серии сначала утверди опорный кадр. Меняй за один ход позу, ракурс или свет. Привязывай следующий запрос к одобренному шагу через `previous_interaction_id` при доступной истории Interactions либо снова подай проверенный исходник. При дрейфе начни заново от него. Для точных подписей укажи строку и место, проверь посимвольно. При необходимости фактических данных отдельно включай поддерживаемый поиск Google по вебу или изображениям и сохраняй атрибуцию.

## Пример Interactions API для 2.1

```json
{
  "model": "gemini-nano-banana-2.1",
  "input": "A cinematic anime establishing shot of an empty rooftop in the rain. Indigo sky, amber reflections. A single antenna on the far left. No letters or logos.",
  "response_format": {"type": "image", "aspect_ratio": "16:9", "image_size": "2K"}
}
```

Размер задавай с заглавной K. Кроме обычных пропорций доступны 1:4, 4:1, 1:8 и 8:1. На панораме проверь швы, повторяющиеся окна и крайние объекты. При переходе на `generateContent` пересобери запрос через `generationConfig.imageConfig` с `aspectRatio` и `imageSize`. Не отправляй оба формата полей одновременно.

## Специальные задачи Nano Banana 3

- Прозрачный объект. Передай `response_format.background` со значением `transparent` и `mime_type` равным `image/png`. Для `generateContent` используется `imageConfig.background`. Проверь реальный альфа-канал на белом и тёмном фоне.
- Строгая региональная правка. Передай исходник и бинарную маску PNG того же размера с ролями `base_image` и `mask` через `reference_type` в метаданных Interactions. Белая область меняется, чёрная сохраняется. Сверь неизменяемые пиксели. Не переносить полярность на Ideogram.
- Разделение сцены. Для растрового монтажа запроси 3–6 полноразмерных слоёв с общим холстом. Для отдельного объекта используй сегментацию. Для векторной вёрстки предусмотрены многослойный SVG и плоское PNG-превью. Проверь реконструкцию композиции и редактируемость надписей.
- Увеличение. Для 2K, 4K или 8K без смены композиции используй `generation_config.image_config.task` со значением `upscale` в Interactions либо `imageConfig.task` со значением `UPSCALE` в generateContent. Сверь соотношение сторон и мелкие детали.

```json
{
  "model": "gemini-nano-banana-3",
  "input": "One painted brass hairpin, isolated, crisp silhouette, no cast shadow or halo.",
  "response_format": {"type": "image", "background": "transparent", "mime_type": "image/png", "aspect_ratio": "1:1", "image_size": "2K"}
}
```

При ошибке сначала проверь модель и метод, типы вложений, число референсов и совместимость режима. Если ответ содержит только текст, проверь статус и наличие данных изображения перед выдачей.
