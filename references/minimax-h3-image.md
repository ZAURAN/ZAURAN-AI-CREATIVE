# MiniMax H3 Image и Image Highspeed

Проверено 14 декабря 2026. [Руководство MiniMax](https://platform.minimax.io/docs/guides/image-generation.md) · [Генерация](https://platform.minimax.io/docs/api-reference/image-generation-h3-generations) · [Правка](https://platform.minimax.io/docs/api-reference/image-generation-h3-edits).

Выбирай `MiniMax-H3-Image` для изображений или `MiniMax-H3-Image-Highspeed` для быстрых проб. Параметры одинаковы. Зафиксируй ID, тип задачи, пропорции, объекты и надписи. Для движения и звука используй [H3 Video](minimax-h3.md).

## Генерация и размер

`POST /v1/images/generations` принимает текст. Пример вертикального кадра без референсов.

```json
{
  "model": "MiniMax-H3-Image-Highspeed",
  "prompt": "Vertical product still. A single amber perfume bottle on matte blue stone. Keep the cap centered. The label reads exactly ‘MIRA’. Soft rim light from the left. No other lettering.",
  "aspect_ratio": "9:16",
  "area": "2K",
  "n": 1,
  "response_format": "url"
}
```

Выбери один режим размера.

- `size` отсутствует или `auto`. Укажи `aspect_ratio` как `auto` либо X:Y с целыми сторонами 1–300 и отношением от 1:3 до 3:1. `area` задаёт целевую площадь 1K, 2K или 4K (последняя по умолчанию). Фактические размеры смотри в `data[].size`.
- Точное `size`, например `1080x1920`. От 655 360 до 20 000 000 пикселей при тех же пропорциях. Убери `area` и `aspect_ratio`, иначе HTTP 400.

`n` от 1 до 10. Форматы JPEG, PNG и WebP. Промпт до 32 000 символов. При `disable_prompt_enhanced: true` в генерации задай точный размер или явное отношение сторон и вынеси главное в начало, действует примерно 4096 токенов. В редакторе улучшение включено всегда. Проверь `data[].revised_prompt`, особенно текст и запреты.

## Правка и приёмка

`POST /v1/images/edits` принимает 1–16 референсов. В JSON используй `images[].image_url` с доступным URL, data URI или `mm_file://` для загруженного файла. Для multipart передай файлы `image` в порядке упоминания с единицы. Указывай конкретные роли и предел замены.

“Keep image 1 as the exact base. Apply only the frosted glass finish from image 2 to the bottle body. Preserve the cap, the MIRA lettering, all reflections on the cap and the background.”

Сверь геометрию, текст и материал с базой. Читай ошибки каждого элемента, скачай успешные результаты в проект. Для `stream: true` выбери `url` и сопоставляй по `image_index`, порядок завершения произвольный. Для `b64_json` выключи стриминг. Отдельный [H3-Image-Context-IR](https://platform.minimax.io/docs/api-reference/image-generation-h3-context-ir) возвращает улучшенный промпт без рендера. Не запускай его автоматически.
