"""
Заполнение дневника демо-поездками и сгенерированными обложками/фото.
Запуск: python manage.py seed
"""
import io
import random
from datetime import date, timedelta

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw, ImageFont

from diary.models import Country, Photo, Trip


def make_image(width, height, colors, label=''):
    """Простая градиентная картинка с подписью."""
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    c1, c2 = colors
    for y in range(height):
        t = y / max(height - 1, 1)
        r = int(c1[0] * (1 - t) + c2[0] * t)
        g = int(c1[1] * (1 - t) + c2[1] * t)
        b = int(c1[2] * (1 - t) + c2[2] * t)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # декоративные круги
    rnd = random.Random(hash(label) % 10_000)
    for _ in range(6):
        x = rnd.randint(0, width)
        y = rnd.randint(0, height)
        rad = rnd.randint(30, 90)
        alpha_color = tuple(min(255, c + 40) for c in c1)
        draw.ellipse([x - rad, y - rad, x + rad, y + rad], outline=alpha_color, width=2)

    if label:
        try:
            font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
        except OSError:
            font = ImageFont.load_default()
        bbox = draw.textbbox((0, 0), label, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (width - tw) // 2
        y = (height - th) // 2
        # тень
        draw.text((x + 2, y + 2), label, fill=(0, 0, 0), font=font)
        draw.text((x, y), label, fill=(255, 255, 255), font=font)

    buf = io.BytesIO()
    img.save(buf, format='JPEG', quality=88)
    buf.seek(0)
    return ContentFile(buf.read(), name=f'{label or "img"}.jpg')


TRIPS_DATA = [
    {
        'title': 'Неделя в Токио',
        'country': 'Япония',
        'start': date(2024, 3, 10),
        'end': date(2024, 3, 17),
        'story': (
            'Токио встретил неоновыми вывесками и запахом рамена.\n\n'
            'Первые дни провёл в Сибуе и Синдзюку: толпы, переходы, '
            'огромные экраны. Потом — тихие улочки Янаки и храм Сэнсо-дзи.\n\n'
            'Обязательно попробуйте суши на рынке Цукидзи (или Тоёсу) '
            'и поднимитесь на обзорную площадку Shibuya Sky на закате.'
        ),
        'colors': ((15, 23, 42), (190, 24, 93)),
        'photos': ['Сибуя', 'Сэнсо-дзи', 'Ночной Токио'],
    },
    {
        'title': 'Альпы и озёра: Швейцария',
        'country': 'Швейцария',
        'start': date(2023, 7, 5),
        'end': date(2023, 7, 14),
        'story': (
            'Из Цюриха — в Интерлакен, а оттуда ежедневно на поезде '
            'к Юнгфрау и Гриндельвальду.\n\n'
            'Вода в озёрах бирюзовая, воздух холодный даже летом. '
            'Лучший день — подъём на Шилтхорн и панорама Бернских Альп.\n\n'
            'Сыр, шоколад и точность расписания поездов — это не миф.'
        ),
        'colors': ((8, 47, 73), (56, 189, 248)),
        'photos': ['Интерлакен', 'Озеро Бриенц', 'Вершины'],
    },
    {
        'title': 'Рим за пять дней',
        'country': 'Италия',
        'start': date(2022, 9, 12),
        'end': date(2022, 9, 16),
        'story': (
            'Рим — это город, где история лежит под ногами.\n\n'
            'Колизей, Форум, Ватикан, фонтан Треви и вечерние прогулки '
            'по Трастевере. Еда — отдельное приключение: карбонара, '
            'артишоки и джелато на каждом углу.\n\n'
            'Совет: бронируйте билеты в музеи заранее и носите удобную обувь.'
        ),
        'colors': ((120, 53, 15), (251, 191, 36)),
        'photos': ['Колизей', 'Фонтан Треви', 'Ватикан'],
    },
    {
        'title': 'Северный край: Исландия',
        'country': 'Исландия',
        'start': date(2024, 6, 1),
        'end': date(2024, 6, 10),
        'story': (
            'Круговой маршрут вокруг острова — одно из самых сильных '
            'впечатлений в жизни.\n\n'
            'Гейзеры, водопады Сельяландсфосс и Скоугафосс, чёрные пляжи '
            'и лавовые поля. Погода меняется каждые 20 минут.\n\n'
            'Если повезёт — увидите китов у северного побережья.'
        ),
        'colors': ((15, 118, 110), (165, 243, 252)),
        'photos': ['Водопад', 'Чёрный пляж', 'Гейзер'],
    },
    {
        'title': 'Стамбул: два континента',
        'country': 'Турция',
        'start': date(2023, 11, 3),
        'end': date(2023, 11, 9),
        'story': (
            'Город, где Европа встречается с Азией через Босфор.\n\n'
            'Айя-София, Голубая мечеть, Гранд-базар и паромы на Принцевы острова. '
            'Чай в маленьких стаканах, кошачьи компании и закаты с Галатской башни.\n\n'
            'Обязательно попробуйте кебаб и баклаву в старом городе.'
        ),
        'colors': ((30, 58, 138), (251, 146, 60)),
        'photos': ['Айя-София', 'Босфор', 'Гранд-базар'],
    },
    {
        'title': 'Осень в Санкт-Петербурге',
        'country': 'Россия',
        'start': date(2024, 10, 15),
        'end': date(2024, 10, 20),
        'story': (
            'Золотая осень в Петербурге — особое удовольствие.\n\n'
            'Эрмитаж, прогулки по набережным, крыши, кофейни и '
            'долгие разговоры. Погода хмурая, но это часть атмосферы.\n\n'
            'Вечером — театр или просто Нева с видом на Дворцовый мост.'
        ),
        'colors': ((30, 41, 59), (148, 163, 184)),
        'photos': ['Эрмитаж', 'Нева', 'Крыши'],
    },
]


class Command(BaseCommand):
    help = 'Заполняет базу демо-поездками и изображениями'

    def handle(self, *args, **options):
        if Trip.objects.exists():
            self.stdout.write(self.style.WARNING('Данные уже есть — пропускаю seed.'))
            return

        for item in TRIPS_DATA:
            country, _ = Country.objects.get_or_create(name=item['country'])
            trip = Trip.objects.create(
                title=item['title'],
                country=country,
                start_date=item['start'],
                end_date=item['end'],
                story=item['story'],
            )
            cover = make_image(1200, 750, item['colors'], item['title'][:28])
            trip.cover.save(f'cover_{trip.pk}.jpg', cover, save=True)

            for i, caption in enumerate(item['photos']):
                photo = Photo(trip=trip, caption=caption, order=i)
                img = make_image(900, 675, item['colors'], caption)
                photo.image.save(f'photo_{trip.pk}_{i}.jpg', img, save=True)

            self.stdout.write(f'  + {trip.title}')

        self.stdout.write(self.style.SUCCESS(f'Готово: {Trip.objects.count()} поездок.'))
