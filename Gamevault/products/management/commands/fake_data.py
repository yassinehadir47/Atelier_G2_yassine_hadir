from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Category, Product
import random


class Command(BaseCommand):
    help = 'Generates fake gaming product data'

    def handle(self, *args, **options):
        faker = Faker('en_US')

        # Create 5 categories
        categories = []
        gaming_categories = ['Action Games', 'RPG Games', 'Controllers & Accessories', 'Gaming Headsets', 'Merchandise']
        for cat_name in gaming_categories:
            slug = faker.slug()
            category, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'slug': slug}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Category created: {cat_name}')

        # Map product names to their image filenames and categories
        products_data = [
            {
                'name': 'Elden Ring - Deluxe Edition',
                'image': 'products/elden-ring-deluxe-edition-deluxe-edition-pc-jeu-steam-europe-cover.jpg',
                'category': 'RPG Games',
                'price': round(random.uniform(350, 500), 2),
            },
            {
                'name': 'Cyberpunk 2077 - Complete Edition',
                'image': 'products/cyberpunk-2077.jpg',
                'category': 'Action Games',
                'price': round(random.uniform(250, 400), 2),
            },
            {
                'name': 'Xbox Elite Series 2 Controller',
                'image': 'products/microsoft-xbox-elite-series-2-noir.jpg',
                'category': 'Controllers & Accessories',
                'price': round(random.uniform(900, 1200), 2),
            },
            {
                'name': 'PlayStation 5 DualSense Controller',
                'image': 'products/manette-sony-dualsense-blanc.jpg',
                'category': 'Controllers & Accessories',
                'price': round(random.uniform(600, 850), 2),
            },
            {
                'name': 'SteelSeries Arctis Nova Pro Headset',
                'image': 'products/steelseries_arctis_nova_pro_headset.jpg',
                'category': 'Gaming Headsets',
                'price': round(random.uniform(1500, 2200), 2),
            },
            {
                'name': 'Zelda: Tears of the Kingdom',
                'image': 'products/Tears-of-the-Kingdom-wallpaper-1024x576.jpg',
                'category': 'Action Games',
                'price': round(random.uniform(350, 500), 2),
            },
            {
                'name': 'God of War Ragnarök',
                'image': 'products/god_of_war_ragnarok.jpg',
                'category': 'Action Games',
                'price': round(random.uniform(300, 450), 2),
            },
            {
                'name': 'Gaming Mouse Pad XL',
                'image': 'products/520-26_lg_3.jpg',
                'category': 'Merchandise',
                'price': round(random.uniform(80, 150), 2),
            },
        ]

        # Build a lookup dict for categories by name
        cat_lookup = {cat.name: cat for cat in categories}

        for i, data in enumerate(products_data):
            product, created = Product.objects.get_or_create(
                name=data['name'],
                defaults={
                    'description': faker.text(max_nb_chars=450),
                    'price': data['price'],
                    'stock': random.randint(5, 50),
                    'category': cat_lookup.get(data['category'], categories[0]),
                    'image': data['image'],
                }
            )
            if created:
                self.stdout.write(f'Product {i+1} created: {data["name"]}')
            else:
                # Update image if product already exists
                product.image = data['image']
                product.save()
                self.stdout.write(f'Product {i+1} updated: {data["name"]}')
