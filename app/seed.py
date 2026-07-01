"""Seed database with Café Aizawl content from the frontend."""

from sqlalchemy.orm import Session

from app.models import MenuItem, SiteSettings

MENU_ITEMS = [
    {
        "name": "Mizo Pour-Over",
        "description": "Single-origin Sialhawk beans, hand-poured to bring out bright citrus notes.",
        "price": 180,
        "sort_order": 1,
    },
    {
        "name": "Hill Mist Latte",
        "description": "Double espresso layered with steamed milk and a whisper of wild honey.",
        "price": 220,
        "sort_order": 2,
    },
    {
        "name": "Espresso Khawvel",
        "description": "A bold, syrupy double shot — chocolate, dark cherry, lingering finish.",
        "price": 140,
        "sort_order": 3,
    },
    {
        "name": "Cardamom Cold Brew",
        "description": "16-hour slow brew infused with crushed cardamom from the Champhai hills.",
        "price": 200,
        "sort_order": 4,
    },
    {
        "name": "Sawhthing Mocha",
        "description": "House ganache, espresso, steamed milk and a pinch of local ginger spice.",
        "price": 240,
        "sort_order": 5,
    },
    {
        "name": "Saidam Filter Coffee",
        "description": "South-style decoction meets Mizoram beans — frothy, strong, deeply nostalgic.",
        "price": 160,
        "sort_order": 6,
    },
    {
        "name": "Cold Coffee",
        "description": "Chilled double-shot espresso shaken with milk, topped with whipped cream and cocoa.",
        "price": 190,
        "sort_order": 7,
    },
    {
        "name": "Chocolate Milkshake",
        "description": "Thick, creamy milkshake blended with dark cocoa and a hint of vanilla.",
        "price": 210,
        "sort_order": 8,
    },
    {
        "name": "Strawberry Milkshake",
        "description": "Fresh hill strawberries blended with cold milk — pink, fruity, and refreshing.",
        "price": 220,
        "sort_order": 9,
    },
]

SITE_SETTINGS = {
    "tagline": "Hill-grown coffee, brewed with heart.",
    "hero_subtitle": (
        "A neighbourhood roastery pouring single-origin beans from Mizoram's mist-covered farms — "
        "slow, careful, and unmistakably ours."
    ),
    "about_title": "Rooted in the hills we call home.",
    "about_paragraph_1": (
        "Café Aizawl began in a wooden room above Bara Bazar, with one borrowed grinder and a stubborn "
        "belief that Mizoram could grow coffee worth travelling for."
    ),
    "about_paragraph_2": (
        "Today we work directly with smallholder farmers across Champhai, Sialhawk, and Hnahlan — paying "
        "fairly, sharing notes, and roasting only what's in season. Every cup carries a name, a village, and a story."
    ),
    "owner_name": "The Owner",
    "owner_title": "Founder & head roaster, Café Aizawl",
    "owner_image_url": "",
    "stat_partner_farms": "12",
    "stat_avg_altitude": "1,400m",
    "stat_roasting_since": "2019",
    "address_line_1": "Zarkawt Main Road",
    "address_line_2": "Aizawl, Mizoram 796007",
    "hours_weekday": "Mon – Sat · 8am – 9pm",
    "hours_sunday": "Sunday · 9am – 6pm",
    "phone": "+91 98765 43210",
    "email": "hello@cafeaizawl.in",
    "maps_embed_url": "https://www.google.com/maps?q=Aizawl,Mizoram&output=embed",
    "menu_note": "Roasted in-house every Tuesday. Beans rest a week before they meet your cup.",
}


def seed_database(db: Session) -> None:
    if not db.query(SiteSettings).first():
        db.add(SiteSettings(**SITE_SETTINGS))

    if db.query(MenuItem).count() == 0:
        for item in MENU_ITEMS:
            db.add(MenuItem(**item))

    db.commit()
