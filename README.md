# Travel Diary — дневник путешественника (вариант 20)

Онлайн-дневник для записей о поездках на Django.

## Страницы

| URL | Описание |
|---|---|
| `/` | Главная: карточки поездок (название, даты, страна), поиск и фильтр по стране, пагинация |
| `/trip/<id>/` | Страница поездки: полный рассказ и галерея фотографий |
| `/map/` | «Карта путешествий» — статичная страница с текстом «Здесь когда-нибудь будет карта!» |
| `/admin/` | Админ-панель (поездки, страны, фотографии inline) |

## Модели (ER)

- **Country** — страна (name)
- **Trip** — поездка: title, country (FK), start_date, end_date, story, cover
- **Photo** — фотография: trip (FK), image, caption, order

Связи: Country 1—N Trip, Trip 1—N Photo.

## Быстрый запуск

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed             # демо-поездки + сгенерированные картинки
python manage.py createsuperuser  # опционально
python manage.py runserver
```

Откройте http://127.0.0.1:8000/

## Структура проекта

```
travel_diary/
├── config/           # settings, urls, wsgi, asgi
├── diary/
│   ├── models.py     # Country, Trip, Photo
│   ├── views.py      # список, деталь, карта
│   ├── admin.py
│   ├── urls.py
│   ├── management/commands/seed.py
│   ├── static/diary/ # css, js
│   └── templates/diary/
├── manage.py
└── requirements.txt
```

## Соответствие заданию (вариант 20)

1. **Главная** — список поездок: название, даты, страна (+ обложка/превью).
2. **Страница поездки** — полный рассказ и фотографии; переход по клику с главной.
3. **Карта путешествий** — статичная страница с требуемым текстом.

Дополнительно: поиск, фильтр по стране, пагинация, анимации появления карточек, админка с inline-фото, команда `seed`.
