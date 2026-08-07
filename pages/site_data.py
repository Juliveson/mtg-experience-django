"""Single source of truth for brand copy, imagery and roster data."""

BRAND = {
    "name": "MTG Experience",
    "full_name": "MTG Experience Talent Management",
    "tagline": "Where talent becomes influence.",
    "email": "hello@mtgexperience.co.ke",
    "phone": "+254 712 345 678",
    "phone_href": "+254712345678",
    "location": "Nairobi, Kenya",
    "street_address": "Westlands",
    "locality": "Nairobi",
    "country": "KE",
    "founding_year": "2021",
}

NAV_LINKS = [
    {"url_name": "pages:home", "label": "Home"},
    {"url_name": "pages:about", "label": "About"},
    {"url_name": "pages:creators", "label": "Creators"},
    {"url_name": "pages:contact", "label": "Contact"},
]

SOCIALS = [
    {"label": "Instagram", "href": "https://instagram.com/", "icon": "instagram"},
    {"label": "TikTok", "href": "https://tiktok.com/", "icon": "tiktok"},
    {"label": "YouTube", "href": "https://youtube.com/", "icon": "youtube"},
    {"label": "X", "href": "https://x.com/", "icon": "x"},
]


def _unsplash(photo_id: str, width: int = 900) -> str:
    return f"https://images.unsplash.com/photo-{photo_id}?auto=format&fit=crop&w={width}&q=70"


IMAGES = {
    "hero_main": _unsplash("1585699324551-f6c309eedeca", 1200),
    "hero_studio": _unsplash("1598488035139-bdbb2231ce04"),
    "hero_crowd": _unsplash("1503095396549-807759245b35"),
    "creator_desk": _unsplash("1516251193007-45ef944ab0c6"),
    "stage": _unsplash("1501281668745-f7f57925c3b4", 1100),
    "film_set": _unsplash("1579965342575-16428a7c8881"),
    "podcast": _unsplash("1590602847861-f357a9332bbc"),
    "meeting": _unsplash("1552664730-d307ca884978"),
    "mic": _unsplash("1505236858219-8359eb29e329"),
    "portrait_man": _unsplash("1507003211169-0a1dd7228f2d"),
    "portrait_woman": _unsplash("1531123897727-8f129e1688ce"),
    "portrait_style": _unsplash("1521572163474-6864f9cf17ab"),
    "camera": _unsplash("1492691527719-9d1e07e534b4"),
}

STATS = [
    {"value": 12, "suffix": "+", "label": "Creators represented", "icon": "users"},
    {"value": 40, "suffix": "+", "label": "Brand collaborations", "icon": "handshake"},
    {"value": 150, "suffix": "+", "label": "Shows and activations", "icon": "sparkles"},
    {"value": 5, "suffix": "", "label": "Years in the market", "icon": "calendar"},
]

SERVICES = [
    {
        "title": "Talent Management",
        "body": (
            "We represent and manage creators, handling bookings, negotiations and the day to day "
            "business so talent can stay focused on the work."
        ),
        "icon": "users",
    },
    {
        "title": "Creator Development",
        "body": (
            "We help creators sharpen their personal brand, content strategy and professional "
            "presence, from positioning right down to production quality."
        ),
        "icon": "sparkles",
    },
    {
        "title": "Brand Partnerships",
        "body": (
            "We connect creators with brands for campaigns that feel authentic, land with real "
            "audiences and hold up commercially."
        ),
        "icon": "handshake",
    },
    {
        "title": "Opportunities",
        "body": (
            "We open doors to events, media features, hosting gigs, ambassador roles and the kind "
            "of rooms that move a career forward."
        ),
        "icon": "calendar",
    },
]

VALUES = [
    {
        "title": "Long term relationships",
        "body": (
            "We are not chasing quick placements. We sign people we intend to build with over "
            "years, not weeks."
        ),
    },
    {
        "title": "Creative first",
        "body": (
            "Business decisions never come at the cost of a creator's voice. The work has to still "
            "sound like them."
        ),
    },
    {
        "title": "Professional standards",
        "body": (
            "Clear contracts, clear timelines, clear reporting. Brands should never have to wonder "
            "what they are getting."
        ),
    },
]

MILESTONES = [
    {
        "year": "Founded",
        "body": (
            "MTG Experience started around the momentum of Mokaya The Goat, built on one simple "
            "idea: creators do better work when the business side is properly handled."
        ),
    },
    {
        "year": "Roster",
        "body": (
            "The company opened up to represent comedians, presenters, photographers and digital "
            "creators who needed structure and real representation."
        ),
    },
    {
        "year": "Today",
        "body": (
            "MTG Experience operates as a full talent management company, pairing a growing roster "
            "with brands, agencies, event organisers and media houses."
        ),
    },
]

CREATORS = [
    {
        "slug": "mokaya-the-goat",
        "name": "Mokaya The Goat",
        "category": "Comedy",
        "image": IMAGES["hero_main"],
        "blurb": (
            "The face behind the MTG story. Stand up comedian, live host and one of the most "
            "recognisable comedy voices coming out of Nairobi."
        ),
        "link": "https://instagram.com/",
    },
    {
        "slug": "amani-wekesa",
        "name": "Amani Wekesa",
        "category": "Content Creation",
        "image": IMAGES["portrait_man"],
        "blurb": (
            "Short form storyteller building daily skits and street interviews with a loyal, fast "
            "growing audience across TikTok and Reels."
        ),
        "link": "https://tiktok.com/",
    },
    {
        "slug": "zawadi-njoki",
        "name": "Zawadi Njoki",
        "category": "Lifestyle",
        "image": IMAGES["portrait_woman"],
        "blurb": (
            "Lifestyle and beauty creator known for honest reviews, warm on camera presence and "
            "clean branded content that actually converts."
        ),
        "link": "https://instagram.com/",
    },
    {
        "slug": "kelvin-ochieng",
        "name": "Kelvin Ochieng",
        "category": "Digital Media",
        "image": IMAGES["camera"],
        "blurb": (
            "Photographer and video director shaping the visual identity of the roster, from "
            "campaign shoots to behind the scenes films."
        ),
        "link": "https://instagram.com/",
    },
    {
        "slug": "sarah-mwikali",
        "name": "Sarah Mwikali",
        "category": "Entertainment",
        "image": IMAGES["portrait_style"],
        "blurb": (
            "Presenter, event host and radio personality who moves comfortably between corporate "
            "stages and festival crowds."
        ),
        "link": "https://youtube.com/",
    },
    {
        "slug": "the-mtg-collective",
        "name": "The MTG Collective",
        "category": "Content Creation",
        "image": IMAGES["film_set"],
        "blurb": (
            "Our in house creative unit. Writers, editors and producers who help every signed "
            "creator ship better work, faster."
        ),
        "link": "https://youtube.com/",
    },
]
