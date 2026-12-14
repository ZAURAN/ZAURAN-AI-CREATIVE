# HappyWan и HappyWan Prime

Сверено 14 декабря 2026. Инструкция для генерации, монтажа и продолжения видео Alibaba HappyWan. Бывшее имя на Higgsfield — Black Falcon. У Wan 3.0 и Happy Horse другие настройки. Сначала зафиксируй модель, площадку, цель и роль каждого файла. Примеры ниже авторские, проверены без отправки на генерацию.

## 1. Выбор режима

| Задача | Как задать в Alibaba Model Studio | Что описать |
|---|---|---|
| Новый ролик из текста | `input.prompt` без `media`, режим `auto` | План, герой, действие, движение камеры, свет и звук |
| Начало или финал должны совпасть с кадром | `auto` и `first_frame`, `last_frame` или оба | Изменение позы, путь героя и момент прихода в финал |
| Ориентиры по внешности, движению, звуку или стилю | `reference` и материалы `reference_*` | Что перенести из каждого источника, в каких шотах и что исключить |
| Изменение существующего клипа | `edit` и исходный `reference_video`, `ratio: "adaptive"`, `duration: -1` | Когда, где и что меняется, что сохранить в кадре и звуке |
| Действие до или после клипа | `extend` с `reference_video`, `ratio: "adaptive"` | С какой стороны продолжить, состояние на стыке, новое действие |

Значение режима записывается в `parameters.reference_task_type`. По умолчанию действует `auto`. Если нужен доступный в интерфейсе вариант Prime, сохрани его точное имя. Не заменяй стандартную модель ради скорости без учёта задачи и цены.

## 2. Площадки и обозначения

### Alibaba Cloud Model Studio

- Модели `happywan` (стандартная), `happywan-prime` (ускоренная), `happywan-prime-us` (ускоренная для США, Вирджиния). Сверь регион рабочего пространства, модели и ключа. Смотри [API Reference](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference) и [Prime mode](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/prime-mode).
- В `input` нужен хотя бы один из `prompt` или `media`. Инструкции на английском или китайском, предел 25 000 символов, хвост обрезается. Для этого навыка пиши инструкции на английском. Утверждённые реплики оставляй дословно. Проверяй произношение и язык отдельно.
- У каждой записи `input.media` есть `type` и `url`. В API называй входы `Image 1`, `Video 1`, `Audio 1`. Счёт с единицы независимо по каждому типу, в порядке массива. Например, картинка, видео, вторая картинка дают `Image 1`, `Video 1`, `Image 2`. Примеры [официального руководства по промптам](https://help.aliyun.com/en/model-studio/happywan-video-generation-prompt-guide) используют также `@Image1`, `@Video1`, `@Audio1`. Соблюдай форму конкретной среды.
- Опорные кадры и `reference_*` взаимоисключаются. Для одного кадра и заданной музыки в режиме References передай изображение как `reference_image`, звук как `reference_audio`. Согласуй ослабление требования к первому кадру, если требовалось точное совпадение.
- Для `extend` в API есть расхождение. Описание поля требует только видео, раздел Media combinations показывает также картинку или звук. Для переносимого запроса передавай только исходное видео. Дополнительные материалы используй после подтверждения в выбранном интерфейсе.

### Higgsfield

В [генераторе HappyWan](https://higgsfield.ai/happy-wan) выбери вкладку. Для ссылок на вложения вводи `@` и выбирай реальный материал. Пользовательский тег вместе с назначением сохрани в карте источников. Не вставляй JSON в текстовое поле.

- **References** — текст или мультимодальная постановка, до 50 изображений, 10 видео и 10 аудио. Видео суммарно до 45 с, звук отдельно до 45 с. Формат Auto или одно из шести явных соотношений сторон.
- **Frames** — первый, последний либо оба кадра.
- **Edit** и **Extend** — одно исходное видео, дополнительно до 50 изображений и 10 аудиофайлов. Edit сохраняет длину исходника. В остальных режимах доступно 2–45 с целыми секундами.
- Настройки 480p, 720p и 1080p, нативный звук можно включить или отключить. Перед запуском проверь фактические ограничения и стоимость в интерфейсе. [Описание режимов Higgsfield](https://higgsfield.ai/blog/happy-wan-on-higgsfield).

### Magnific MCP

По каталогу `video_models_list` на дату проверки доступны бета-версии `happy-wan` и `happy-wan-prime`. Уточни текущую схему генератора перед выполнением. Каталог модели указывает до 45 с, описание инструмента `video_generate` ограничивает вызов 30 с. Применяй более строгий предел, длинные сцены планируй по частям.

- Нужны `prompt` до 20 000 символов, `duration` 2–45 с, `aspectRatio` и `resolution` (480p, 720p, 1080p). Выбери 16:9, 9:16, 1:1, 4:3, 3:4 или 21:9. Начальный кадр может определять формат автоматически.
- Выбери либо `keyframes.start` и/или `keyframes.end`, либо `references[]`. Заключительный кадр допустим отдельно. Для референсов пределы по типам — 50 изображений, 10 видео и 10 аудио. Видео до **100 МБ** за файл, изображение до 30 МБ, звук до 15 МБ.
- Аудио передавай элементом `references[]` типа `audio` вместе с визуальным референсом. Один стартовый кадр этого условия не выполняет. Не подставляй `audioUrl`. Не обещай Edit или Extend по наличию одноимённых режимов у другой площадки.

## 3. Как собрать промпт

1. Дай роли источников. Для каждого укажи объект, нужное свойство и область действия. Из видео можно взять только траекторию камеры на выбранном отрезке, исключив героя, фон и исходную музыку.
2. Укажи цель, формат кадра и визуальный стиль. Для единого плана явно запрети склейки. Для монтажной сцены пронумеруй планы либо задай смежные интервалы без пропусков. Внутри промпта можно отметить событие с точностью 0,1 с. Длительность запроса остаётся целой, фактическое попадание нужно проверить.
3. В каждом плане опиши, кто где находится, что видит и делает, как движется камера и в какой позе заканчивается действие. Назови точку склейки. Проверь направление взгляда, одежду, руку с предметом, свет и линию движения. Для сложной сцены используй [постановку](cinematic-orchestration.md).
4. Привяжи точную реплику к говорящему и моменту. Для шумов назови источник, для музыки — характер, вход и выход. Ограничения формулируй конкретно, например “Keep the rain and the bell. No music or subtitles.” Дорожка с тишиной и файл без аудиодорожки различаются.
5. Для правок опиши изменение через диапазон времени, номер плана или событие. Не пересказывай весь сюжет, если меняется только один предмет. Для соединения разных клипов опиши недостающее действие и порядок источников. В руководстве есть пример соединения до 10 клипов. Не придумывай отдельное API-значение `bridge`.

### Горизонтальная манга под аниме

В [Manga Director](manga-director.md) передавай один ряд из двух или трёх панелей как `storyboard` с явным порядком чтения в режиме референсов. Для совпадения композиций укажи `grid of shot panels`. Напиши, что должна показывать каждая фаза, откуда взять цвет, внешность и свет. Цель — чистое полноэкранное аниме 16:9. Если нужны точные опорные кадры, выбери Frames и подай чистые изображения без сетки. Синхронизируй нижнюю полосу отдельно при монтаже. Следующий пример показывает другой случай с двумя рядами.

### Манга → аниме, 12 секунд

Используй **storyboard** для порядка действий с возможностью менять композицию. Если сами панели задают нужные позы и композицию, укажи **grid of shot panels** и порядок чтения. Для начала с конкретного рисунка без дополнительных референсов выбирай Frames. Страница с несколькими панелями как буквальный первый кадр может оставить сетку в видео.

Пример для Higgsfield. Первый файл — оригинальная страница из четырёх панелей, второй — утверждённый лист героини. Привяжи реальные теги вместо обозначений примера. Длительность 12 с, 9:16, звук включён.

```text
Use @Image1 as a storyboard. Read the top row left to right, then the bottom row left to right. Use @Image2 for the courier’s face, short dark hair, two brass hairpins above her left ear and red raincoat throughout.
Full-screen hand-drawn anime, deep indigo shadows and warm gold highlights. Render each shot edge to edge. No panel borders, captions or speech bubbles.

00:00–00:03 Wide rooftop view from behind. A golden spark falls diagonally toward the courier. She turns to screen right. Steady rain.
00:03–00:05 Cut to her eye. The spark crosses its reflection. She gasps. Cut on the blink.
00:05–00:09 Close on her cupped hands. The spark lands with a soft splash and unfolds into one tiny luminous fish. Her fingers open.
00:09–00:12 Side profile. Follow the fish as it rises from the open palms toward the upper right. Her gaze follows it. A single bell rings as it clears her hands. Keep the rain low. No dialogue or music.
```

На проверке проследи переход искры в одну рыбку, сторону заколок и направление взгляда. Если модель показывает страницу, явно раздели роли раскадровки и исходного кадра. Если пропущено действие, разгрузи конкретный план или согласуй больше времени.

## 4. Параметры прямого API

| Поле `parameters` | Значения |
|---|---|
| `duration` | Целое 2–45 с либо `-1` для автоматической длины по умолчанию. Для Edit только `-1` |
| `resolution` | `480P`, `720P`, `1080P` (по умолчанию) |
| `ratio` | `adaptive` по умолчанию, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`. Для Edit и Extend только `adaptive` |
| `audio` | По умолчанию `true`. При `false` видеоролик не содержит звуковой дорожки |
| `return_last_frame` | `true` добавляет отдельный JPEG для продолжения. По умолчанию `false` |
| `output_format` | `mp4` по умолчанию или `mov`. Обычная частота 24 кадра/с |
| `watermark` | Логическое значение, по умолчанию `false` |

### Проверка входов Alibaba

| Тип | Количество и время | Файлы |
|---|---|---|
| `first_frame`, `last_frame` | До одного каждого типа | Те же ограничения изображения, что ниже |
| `reference_image` | До 50 | JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, GIF. До 30 МБ, 240–8000 px по каждой стороне |
| `reference_video` | До 10, по 2–45 с, суммарно ≤45 с | MP4/MOV, H.264 или H.265, до 200 МБ, 240–4096 px по стороне, 24–60 fps |
| `reference_audio` | До 10, по 2–45 с, суммарно ≤45 с отдельно от видео | WAV или MP3 до 15 МБ |

Для изображений и видео длинная сторона не более чем в восемь раз больше короткой. Допускаются доступные сервису HTTP(S) или временные OSS-адреса, для картинок и аудио также data URI. Не публикуй приватные файлы ради ссылки. При использовании временных URL проверь требования SDK к доступу.

## 5. Примеры запросов Alibaba

Используй региональный домен рабочего пространства `https://{WorkspaceId}.{region}.maas.aliyuncs.com`, например регион `ap-southeast-1`. Общий домен DashScope для этой серии не подходит. Создание через `POST /api/v1/services/aigc/video-generation/video-synthesis`. Обязательны `Content-Type: application/json`, `Authorization: Bearer <ключ из защищённого окружения>` и `X-DashScope-Async: enable`. Никогда не сохраняй действительный ключ в документации, промпте или журнале. Адреса `example.com` ниже — заглушки.

### Переход между кадрами

```json
{
  "model": "happywan",
  "input": {
    "prompt": "One continuous shot. The courier slowly opens both palms. A golden fish emerges, rises toward screen right and reaches the final pose. Keep the rooftop fixed. Soft rain, no dialogue.",
    "media": [
      {"type": "first_frame", "url": "https://example.com/palms.png"},
      {"type": "last_frame", "url": "https://example.com/release.png"}
    ]
  },
  "parameters": {"reference_task_type": "auto", "resolution": "720P", "ratio": "9:16", "duration": 6, "audio": true}
}
```

### Создание по нескольким источникам

```json
{
  "model": "happywan-prime",
  "input": {
    "prompt": "Image 1 defines the courier and her costume. Borrow only the upward camera tilt from Video 1. Image 2 defines the rooftop. The courier watches a single golden fish rise. Play the bell from Audio 1 as it enters the sky. No speech.",
    "media": [
      {"type": "reference_image", "url": "https://example.com/courier.png"},
      {"type": "reference_video", "url": "https://example.com/tilt.mp4"},
      {"type": "reference_image", "url": "https://example.com/roof.jpg"},
      {"type": "reference_audio", "url": "https://example.com/bell.wav"}
    ]
  },
  "parameters": {"reference_task_type": "reference", "resolution": "1080P", "ratio": "9:16", "duration": 8, "audio": true, "return_last_frame": true}
}
```

### Локальная правка

```json
{
  "model": "happywan",
  "input": {
    "prompt": "In Video 1, from 2.0s to 4.5s change only the illuminated sign in the background from blue to amber. Preserve all lettering, the courier, camera motion, rain and original audio.",
    "media": [{"type": "reference_video", "url": "https://example.com/roof.mp4"}]
  },
  "parameters": {"reference_task_type": "edit", "resolution": "1080P", "ratio": "adaptive", "duration": -1, "audio": true}
}
```

### Продление после финала

```json
{
  "model": "happywan",
  "input": {
    "prompt": "Extend Video 1 after its end by four seconds. Continue the same upward tilt as the fish clears the rooftop. Match the speed, rain and bell decay at the join.",
    "media": [{"type": "reference_video", "url": "https://example.com/roof.mp4"}]
  },
  "parameters": {"reference_task_type": "extend", "resolution": "720P", "ratio": "adaptive", "duration": 4, "audio": true}
}
```

При одностороннем продлении API возвращает **только новый фрагмент**, `duration` задаёт длину добавки. Сохрани исходник и проверь стык при сборке. При двустороннем выходит **полный клип**, `duration` включает исходное видео и обе добавки. Например, к 8 секундам добавь по 2 с с каждой стороны и укажи 12. Не приклеивай исходник повторно.

## 6. Получение результата и диагностика

- Сохрани `output.task_id`. Опрашивай `GET /api/v1/tasks/{task_id}` на том же домене с авторизацией, например раз в 15 с с ограничением ожидания. При `PENDING` и `RUNNING` не отправляй новый POST. При `FAILED` или `CANCELED` разбери причину. При `UNKNOWN` проверь ID, регион и срок действия.
- При `SUCCEEDED` проверь `output.video_url`, при запросе финального кадра также `output.last_frame_url`. Для ID задачи и ссылки на видео указан срок 24 часа. Сохрани файл в проекте вовремя.
- В [Model Studio](https://www.alibabacloud.com/help/en/model-studio/happywan) учитываются секунды входных и выходных видео по ставке выходного разрешения. Сверь `usage.input_video_duration` и `usage.output_video_duration`. Отключение звука не снижает ставку. У сторонних платформ собственные тарифы.
- Если не совпал хронометраж Edit, проверь реальную длину. API допускает сокращение примерно на 0,2 с. Для точного монтажа сверь первый и последний кадры, начало реплики, звук и точку склейки.
- Перед выдачей сравни с утверждённой версией сюжет, число планов, персонажей, надписи, звук и формат файла по [общей проверке](qa-and-delivery.md).
