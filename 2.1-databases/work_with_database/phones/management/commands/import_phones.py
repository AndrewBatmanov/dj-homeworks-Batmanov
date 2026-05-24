import csv
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from phones.models import Phone


class Command(BaseCommand):
    help = 'Import phones from CSV'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, default='phones.csv')

    def handle(self, *args, **options):
        with open(options['csv_file'], 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter=';')

            for row in reader:
                name = row['name'].strip()
                slug = slugify(name)

                Phone.objects.create(
                    name=name,
                    slug=slug,
                    price=float(row['price'].replace(',', '.').replace(' ', '')),
                    image=row['image'].strip(),
                    release_date=row['release_date'],   # предполагаем формат YYYY-MM-DD
                    lte_exists=(row['lte_exists'] == 'True'),
                )