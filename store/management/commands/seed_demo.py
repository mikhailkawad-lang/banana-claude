"""Seed the store with the AWAD HOME category structure and demo products.

Run:  python manage.py seed_demo
Safe to re-run — existing categories/products are kept, missing ones added.
Prices are demo values: update them in the admin panel.
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from store.models import Category, Product, Specification

CATEGORIES = [
    ("TVs", "tvs", "Neo QLED, QLED & Crystal UHD screens", "📺"),
    ("Refrigerators", "refrigerators", "Bespoke & side-by-side cooling", "❄️"),
    ("Soundbars", "soundbars", "Q-series Dolby Atmos sound", "🔊"),
    ("Washing Machines", "washing-machines", "AI EcoBubble laundry", "🧺"),
    ("Microwaves", "microwaves", "Grill, solo & convection ovens", "🍽️"),
    ("Vacuums", "vacuums", "Jet cordless sticks & robots", "🧹"),
    ("Air Conditioners", "air-conditioners", "WindFree inverter comfort", "🌬️"),
]

PRODUCTS = [
    # (category slug, name, model, price, old_price, stock, featured,
    #  short description, specs [(group, name, value)])
    ("tvs", 'Samsung 65" QLED 4K Q8FA', "QA65Q8FA", 42999, 47999, 5, True,
     "100% Color Volume with Quantum Dot — the TV in our showroom window.",
     [("Display", "Screen size", '65"'),
      ("Display", "Resolution", "4K UHD 3840 × 2160"),
      ("Display", "Panel", "QLED, Quantum Dot"),
      ("Smart", "OS", "Tizen Smart TV"),
      ("Audio", "Sound output", "40 W, Q-Symphony"),
      ("Connectivity", "HDMI", "4 ports")]),
    ("tvs", 'Samsung 55" Crystal UHD DU8000', "UA55DU8000", 24999, None, 8, True,
     "Crystal Processor 4K with slim AirSlim design.",
     [("Display", "Screen size", '55"'),
      ("Display", "Resolution", "4K UHD"),
      ("Smart", "OS", "Tizen"),
      ("Connectivity", "HDMI", "3 ports")]),
    ("tvs", 'Samsung 75" Neo QLED QN85D', "QA75QN85D", 89999, 99999, 2, True,
     "Quantum Matrix mini-LED with 120Hz for a true cinema wall.",
     [("Display", "Screen size", '75"'),
      ("Display", "Panel", "Neo QLED mini-LED"),
      ("Display", "Refresh rate", "120 Hz"),
      ("Audio", "Sound", "60 W Object Tracking Sound")]),
    ("refrigerators", "Samsung Bespoke Bottom-Mount 344L", "RB34C7B5E12", 28999, None, 4, True,
     "Bespoke design with SpaceMax and Digital Inverter compressor.",
     [("Capacity", "Total", "344 L"),
      ("Cooling", "Technology", "All-Around Cooling"),
      ("Energy", "Compressor", "Digital Inverter, 10-yr warranty"),
      ("Dimensions", "W × H × D", "595 × 1850 × 660 mm")]),
    ("refrigerators", "Samsung Side-by-Side 617L RS64", "RS64R5101SL", 52999, 57999, 3, False,
     "SpaceMax side-by-side with water & ice dispenser.",
     [("Capacity", "Total", "617 L"),
      ("Features", "Dispenser", "Water & ice"),
      ("Energy", "Rating", "A+")]),
    ("soundbars", "Samsung HW-Q800D Soundbar", "HW-Q800D", 18999, 21999, 6, True,
     "5.1.2ch Dolby Atmos with wireless subwoofer and Q-Symphony.",
     [("Audio", "Channels", "5.1.2"),
      ("Audio", "Formats", "Dolby Atmos, DTS:X"),
      ("Connectivity", "Inputs", "HDMI eARC, Bluetooth, Wi-Fi")]),
    ("soundbars", "Samsung HW-B550 Soundbar", "HW-B550", 7999, None, 10, False,
     "2.1ch bar with subwoofer — easy home-cinema upgrade.",
     [("Audio", "Channels", "2.1"),
      ("Audio", "Power", "410 W"),
      ("Connectivity", "Inputs", "HDMI, Optical, Bluetooth")]),
    ("washing-machines", "Samsung 9kg AI EcoBubble WW90", "WW90CGC04DTH", 26999, None, 5, True,
     "AI Wash senses fabric and load for perfect care, 1400 rpm.",
     [("Capacity", "Load", "9 kg"),
      ("Performance", "Spin", "1400 rpm"),
      ("Features", "Technology", "AI EcoBubble, Hygiene Steam"),
      ("Energy", "Motor", "Digital Inverter, 20-yr warranty")]),
    ("washing-machines", "Samsung 8kg Front Load WW80", "WW80T3040BS", 18999, 20999, 7, False,
     "EcoBubble cold-water power with Quick Wash 15'.",
     [("Capacity", "Load", "8 kg"),
      ("Performance", "Spin", "1200 rpm")]),
    ("microwaves", "Samsung 40L Grill Microwave MG40", "MG40J5133AT", 6999, None, 9, False,
     "Big 40L capacity with Grill Fry and ceramic enamel interior.",
     [("Capacity", "Volume", "40 L"),
      ("Power", "Microwave", "1000 W"),
      ("Features", "Interior", "Ceramic Enamel")]),
    ("microwaves", "Samsung 23L Solo Microwave MS23", "MS23K3513AK", 3999, 4499, 12, False,
     "Compact solo oven with Quick Defrost.",
     [("Capacity", "Volume", "23 L"),
      ("Power", "Microwave", "800 W")]),
    ("vacuums", "Samsung Jet 90 Cordless Stick", "VS20R9048T2", 15999, 17999, 4, True,
     "200W suction, digital inverter motor, up to 60 min runtime.",
     [("Performance", "Suction", "200 W"),
      ("Battery", "Runtime", "Up to 60 min"),
      ("Features", "Filtration", "5-layer HEPA")]),
    ("vacuums", "Samsung Canister VC18M 1800W", "VC18M21A0SB", 4999, None, 8, False,
     "Powerful bagless canister with anti-tangle turbine.",
     [("Performance", "Power", "1800 W"),
      ("Capacity", "Dustbin", "1.5 L")]),
    ("air-conditioners", "Samsung WindFree 1.5HP Inverter", "AR12TXCA", 23999, 25999, 6, True,
     "WindFree cooling with no direct draft, AI energy saving.",
     [("Cooling", "Capacity", "1.5 HP / 12000 BTU"),
      ("Energy", "Type", "Digital Inverter"),
      ("Features", "Mode", "WindFree, Fast Cool")]),
    ("air-conditioners", "Samsung Digital Inverter 2.25HP", "AR18TVFCC", 32999, None, 3, False,
     "Fast cooling for large rooms with durable Durafin coil.",
     [("Cooling", "Capacity", "2.25 HP / 18000 BTU"),
      ("Energy", "Type", "Digital Inverter")]),
]


class Command(BaseCommand):
    help = "Seed AWAD HOME categories and demo Samsung products."

    def add_arguments(self, parser):
        parser.add_argument(
            "--admin", action="store_true",
            help="Also create a default admin user (admin / awadhome2026).",
        )

    def handle(self, *args, **options):
        for order, (name, slug, tagline, icon) in enumerate(CATEGORIES):
            cat, created = Category.objects.get_or_create(
                slug=slug,
                defaults={"name": name, "tagline": tagline,
                          "icon": icon, "order": order},
            )
            if created:
                self.stdout.write(f"  + category: {name}")

        for (cat_slug, name, model, price, old_price, stock,
             featured, short, specs) in PRODUCTS:
            category = Category.objects.get(slug=cat_slug)
            product, created = Product.objects.get_or_create(
                slug=slugify(name),
                defaults={
                    "category": category,
                    "name": name,
                    "model_number": model,
                    "price": price,
                    "old_price": old_price,
                    "stock_quantity": stock,
                    "is_featured": featured,
                    "short_description": short,
                },
            )
            if created:
                for order, (group, spec_name, value) in enumerate(specs):
                    Specification.objects.create(
                        product=product, group=group,
                        name=spec_name, value=value, order=order,
                    )
                self.stdout.write(f"  + product: {name}")

        if options["admin"]:
            User = get_user_model()
            if not User.objects.filter(username="admin").exists():
                User.objects.create_superuser(
                    "admin", "admin@awadhome.local", "awadhome2026"
                )
                self.stdout.write(self.style.WARNING(
                    "  + admin user created — username: admin, "
                    "password: awadhome2026  (CHANGE THIS after first login!)"
                ))

        self.stdout.write(self.style.SUCCESS("Seed complete."))
