# AWAD HOME — Samsung Authorized Store

A 3D showcase website + stock management system for **AWAD HOME**, built with
Django. It powers:

1. **Stock management** — full admin panel to manage categories, products,
   prices, photos, specifications and stock levels (with in-stock / low-stock /
   out-of-stock indicators and one-click actions).
2. **Product showcase** — photos, prices, discounts and detailed
   specifications for every Samsung home product: TVs, refrigerators,
   soundbars, washing machines, microwaves, vacuums and air conditioners.
3. **In-store kiosk mode** — designed for the Samsung tab in the showroom.
   The ⛶ button in the header switches to full-screen showroom mode with
   bigger touch targets so the sales & marketing team can walk customers
   through the lineup.

The site links to the store's Instagram
([@awad__home](https://www.instagram.com/awad__home)) everywhere a customer
might want to reach out.

## Quick start

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo --admin   # demo catalog + admin user
python manage.py runserver 0.0.0.0:8000
```

Then open:

- **Website:** http://localhost:8000/
- **Admin (stock management):** http://localhost:8000/admin/
  - Username `admin`, password `awadhome2026` — **change this immediately**
    after first login (top right → Change password).

`seed_demo` loads the 7 Samsung categories and 15 demo products with
specifications so you can see the site working right away. Prices are
placeholders — edit them in the admin. Re-running the command is safe; it
never duplicates or overwrites your data.

## Managing stock & products

In the admin panel → **Store → Products**:

- Edit **price** and **stock quantity** directly in the list and press *Save*.
- Colored badges show stock status; filter by *In stock / Low stock /
  Out of stock* in the sidebar.
- Each product page lets you upload **multiple photos** (tick *Is main* for
  the card photo) and add **specifications** grouped into sections
  (e.g. Display, Dimensions).
- *Featured* products appear on the home page; untick *Active* to hide a
  product from the site without deleting it.

Products without an uploaded photo automatically show a stylish placeholder
matching their category.

## Using it on the store tablet

1. Deploy the site (or run it on a PC in the store network) and open it in
   the tablet's browser.
2. Tap the **⛶** button in the header — the site goes full screen with
   larger touch targets (showroom mode).
3. Sellers can search by model number (e.g. *Q8FA*) or browse categories to
   show customers photos, specs, prices and live availability.

## Configuration

Environment variables (all optional):

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev key | Set a real secret in production |
| `DJANGO_DEBUG` | `1` | Set to `0` in production |
| `DJANGO_ALLOWED_HOSTS` | `*` | Comma-separated hostnames |
| `DJANGO_TIME_ZONE` | `Africa/Cairo` | Store's local time zone |
| `STORE_CURRENCY` | `EGP` | Currency label shown next to prices |

For production: set `DJANGO_DEBUG=0`, run `python manage.py collectstatic`,
and serve with gunicorn + nginx (or any Django-compatible host). Uploaded
product photos live in `media/`.

## Tech notes

- **Django 5.2** + SQLite (swap `DATABASES` for Postgres/MySQL if needed).
- **Three.js** (vendored locally at `static/js/three.min.js`) renders the 3D
  hero scene — floating product silhouettes with pointer parallax. Being
  local, it works even if the store connection is offline.
- Product cards and the gallery use pointer-driven 3D tilt (CSS
  `perspective` + JS), so the whole site feels dimensional on desktop while
  staying touch-friendly on the tablet.
