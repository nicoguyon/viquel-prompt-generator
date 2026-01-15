#!/usr/bin/env python3
"""
Viquel Prompt Generator - Interface Streamlit v2.0
===================================================
Upload des images produits → 10 prompts adaptés à l'univers et à la saison.
"""

import streamlit as st
from PIL import Image
import random
from datetime import datetime
import json

# Configuration de la page
st.set_page_config(
    page_title="Viquel Prompt Generator",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A5F;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .prompt-text {
        background: #1a1a2e;
        color: #a8e6cf;
        padding: 15px;
        border-radius: 8px;
        font-family: 'Monaco', monospace;
        font-size: 0.75rem;
        white-space: pre-wrap;
        max-height: 400px;
        overflow-y: auto;
    }
    .universe-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 5px;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# UNIVERS PRODUITS VIQUEL
# =============================================================================

UNIVERSES = {
    "kids_fairy": {
        "name": "👸 Enfant Féerique",
        "description": "Princesses, licornes, magie, couleurs pastels",
        "subjects": [
            "A cheerful 7-year-old girl with sparkly eyes and a bright smile, wearing a soft pink tulle skirt over leggings, a cozy unicorn sweater, and glittery sneakers, her hair in playful pigtails with ribbon bows",
            "An imaginative 6-year-old with curly hair adorned with tiny butterfly clips, wearing a lavender dress with tulle overlay, comfortable tights, and shiny mary-jane shoes",
            "A dreamy 8-year-old girl with long flowing hair and a flower crown, wearing a mint-green cardigan over a star-printed dress, rainbow socks peeking from her canvas shoes"
        ],
        "moods": ["magical wonder, fairy-tale joy, childhood imagination", "playful enchantment, princess dreams, innocent delight", "whimsical adventure, sparkle and wonder, pure happiness"],
        "color_palette": "soft pastels - lavender, rose pink, mint green, powder blue, touches of gold sparkle"
    },
    "kids_adventure": {
        "name": "🦖 Enfant Aventure",
        "description": "Dinosaures, espace, exploration, couleurs vives",
        "subjects": [
            "An energetic 7-year-old boy with tousled hair and a mischievous grin, wearing a dinosaur-print hoodie, comfortable joggers, and well-worn sneakers, a toy explorer badge pinned to his chest",
            "A curious 8-year-old with bright eyes behind round glasses, wearing a space-themed t-shirt, cargo shorts with lots of pockets, and adventure-ready hiking shoes",
            "A spirited 6-year-old with a superhero stance, wearing a colorful striped rugby shirt, durable jeans with grass-stained knees, and light-up sneakers"
        ],
        "moods": ["adventurous spirit, explorer's excitement, boundless energy", "curious discovery, imagination unleashed, playful courage", "wild adventures, dino-sized dreams, unstoppable fun"],
        "color_palette": "vibrant primaries - bold blue, bright red, sunshine yellow, jungle green, orange energy"
    },
    "student": {
        "name": "📚 Étudiant / Lycéen",
        "description": "Vie étudiante, campus, bibliothèque, ambition",
        "subjects": [
            "A focused 17-year-old high school student with a determined expression, wearing a casual but put-together outfit - a quality crewneck sweater over a collared shirt, well-fitted jeans, and clean white sneakers",
            "An ambitious 20-year-old university student with an intellectual air, wearing an oversized cozy sweater, comfortable wide-leg pants, minimal jewelry, hair pulled back practically",
            "A motivated 19-year-old with headphones around their neck, wearing a classic denim jacket over a simple tee, joggers, and trendy chunky sneakers, backpack slung over one shoulder"
        ],
        "moods": ["academic ambition, focused determination, bright future", "studious dedication, intellectual curiosity, campus life", "youthful drive, organized chaos, dreams in progress"],
        "color_palette": "smart casual - navy, burgundy, forest green, cream, touches of university colors"
    },
    "premium": {
        "name": "💼 Premium / Business",
        "description": "Professionnel, luxe discret, élégance parisienne",
        "subjects": [
            "A polished 32-year-old professional with impeccable grooming, wearing a perfectly tailored charcoal wool coat over a crisp white shirt, dark well-fitted trousers, and polished Oxford shoes, subtle designer watch visible",
            "An elegant 35-year-old executive with quiet confidence, wearing a sophisticated camel cashmere coat, cream silk blouse tucked into high-waisted tailored trousers, delicate gold jewelry, leather loafers",
            "A refined 30-year-old creative director with effortless Parisian style, wearing an oversized quality blazer over a simple black turtleneck, wide-leg trousers, and minimalist leather accessories"
        ],
        "moods": ["sophisticated confidence, quiet luxury, professional excellence", "understated elegance, Parisian refinement, aspirational lifestyle", "modern success, timeless taste, effortless polish"],
        "color_palette": "neutral luxury - camel, navy, charcoal, cream, burgundy, subtle gold accents"
    },
    "office": {
        "name": "🗂️ Bureau / Organisation",
        "description": "Productivité, rangement, workspace moderne",
        "subjects": [
            "A organized 28-year-old professional at their thoughtfully designed desk, wearing smart-casual work attire - a quality knit sweater, comfortable but presentable pants, minimal accessories",
            "A productive 34-year-old remote worker with a calm focus, wearing a refined loungewear-to-workwear outfit - elevated basics in neutral tones, reading glasses perched on their nose",
            "A methodical 30-year-old project manager with everything in its place, wearing a structured cardigan over a simple blouse, comfortable slacks, hair neatly styled"
        ],
        "moods": ["organized calm, productive serenity, workspace harmony", "focused efficiency, modern productivity, clean aesthetic", "professional order, methodical excellence, design-forward function"],
        "color_palette": "Scandinavian office - white, soft grey, natural wood tones, black accents, single color pop"
    },
    "lifestyle": {
        "name": "🌿 Lifestyle / Quotidien",
        "description": "Moments de vie, weekend, détente, authentique",
        "subjects": [
            "A relaxed 28-year-old enjoying a slow weekend moment, wearing comfortable loungewear - soft joggers, an oversized knit sweater, wool socks, hair naturally tousled",
            "A content 32-year-old savoring their morning routine, wearing effortlessly casual clothes - a quality t-shirt, well-worn jeans, bare feet on warm wooden floors",
            "A peaceful 26-year-old in a moment of self-care, wearing cozy athleisure - a matching set in soft fabric, hair up in a messy bun, warm mug in hand"
        ],
        "moods": ["slow living contentment, weekend peace, authentic moments", "cozy comfort, life's simple pleasures, genuine wellbeing", "mindful living, natural beauty, everyday joy"],
        "color_palette": "warm naturals - oatmeal, soft white, sage green, warm terracotta, natural wood"
    }
}

# =============================================================================
# MARRONNIERS VIQUEL (Thématiques saisonnières)
# =============================================================================

MARRONNIERS = {
    "rentree": {
        "name": "🎒 Rentrée des Classes",
        "period": "Août - Septembre",
        "environments": [
            "bright school entrance on the first day, morning sunlight streaming through glass doors, excited energy in the air, colorful backpacks everywhere, parents waving goodbye",
            "organized bedroom desk freshly set up for the new school year, brand new supplies neatly arranged, motivational poster on the wall, morning light through curtains",
            "bustling stationery store aisle, shelves stocked with colorful supplies, the excitement of choosing new materials, warm overhead lighting"
        ],
        "actions": [
            "walking confidently through the school gates on day one, product proudly displayed, expression of excited anticipation",
            "carefully organizing new school supplies on the desk, product as the centerpiece, focused preparation for success",
            "selecting the perfect supplies in the store, product held up with satisfaction, the joy of back-to-school shopping"
        ]
    },
    "automne": {
        "name": "🍂 Automne Cosy",
        "period": "Octobre - Novembre",
        "environments": [
            "picturesque park path covered in golden and amber fallen leaves, soft autumn light filtering through remaining foliage, a ornate wooden bench in view",
            "cozy café corner on a rainy autumn day, condensation on the windows, warm lighting, steaming cups, rain pattering softly outside",
            "home living room with autumn light, comfortable throw blanket on the couch, candles lit, view of colorful trees through the window"
        ],
        "actions": [
            "walking through crunchy autumn leaves, product in hand or nearby, enjoying the crisp seasonal air with a content smile",
            "settled into the café corner with a warm drink, product on the table, watching the rain with peaceful contemplation",
            "curled up on the couch with the product, wrapped in cozy layers, embracing the hygge atmosphere"
        ]
    },
    "noel": {
        "name": "🎄 Noël / Fêtes",
        "period": "Décembre",
        "environments": [
            "festive living room with a beautifully decorated Christmas tree, warm fairy lights twinkling, wrapped gifts beneath, crackling fireplace glow",
            "charming Christmas market stall, wooden chalets with twinkling lights, snow dusting the rooftops, the smell of mulled wine and cinnamon in the air",
            "elegant holiday dinner preparation, table being set with care, candles and greenery as decoration, warm family atmosphere"
        ],
        "actions": [
            "placing a wrapped product under the tree as a gift, the warm glow of lights on their face, holiday joy evident",
            "browsing the Christmas market with the product, wrapped in a warm scarf, cheeks rosy from the cold, holiday spirit bright",
            "preparing the holiday table with the product as a thoughtful gift, anticipation of loved ones arriving"
        ]
    },
    "nouvel_an": {
        "name": "✨ Nouvelle Année",
        "period": "Janvier",
        "environments": [
            "fresh minimalist desk setup for the new year, clean slate aesthetic, vision board on the wall, morning light symbolizing new beginnings",
            "bright organized home office on January 1st, new planner open to the first page, cup of tea, optimistic energy",
            "serene living space with fresh flowers, clutter cleared away, natural light, the calm of a fresh start"
        ],
        "actions": [
            "writing first goals of the year with the product, expression of determination and hope, ready to conquer",
            "organizing the new year with the product as essential tool, methodical and motivated, building new habits",
            "starting a new chapter with the product, peaceful and purposeful, embracing change"
        ]
    },
    "printemps": {
        "name": "🌸 Printemps / Renouveau",
        "period": "Mars - Avril",
        "environments": [
            "blooming cherry blossom park with petals floating in the gentle breeze, soft pink and white flowers everywhere, fresh spring morning light",
            "bright outdoor café terrace with the first warm sun of spring, potted tulips on tables, people enjoying being outside again",
            "open window letting in fresh spring air, light curtains billowing, view of budding trees, birdsong implied"
        ],
        "actions": [
            "enjoying the spring blossoms with the product nearby, face turned toward the warming sun, deep breath of fresh air",
            "seated at the sunlit terrace with the product, shedding winter layers, embracing the new season's energy",
            "working by the open window with the product, spring breeze refreshing the space, renewal in the air"
        ]
    },
    "ete": {
        "name": "☀️ Été / Vacances",
        "period": "Juin - Juillet",
        "environments": [
            "sun-drenched beach promenade at golden hour, palm trees swaying, the Mediterranean sea sparkling in the background, vacation vibes",
            "charming outdoor terrace of a summer rental, linen tablecloth, fresh fruits on the table, cicada-filled warmth",
            "bustling airport terminal before summer vacation, excitement of travel, sunglasses pushed up on head, adventure awaits"
        ],
        "actions": [
            "strolling the promenade with the product, summer outfit flowing, carefree vacation energy radiating",
            "relaxing on the terrace with the product, reading a book, the epitome of summer leisure",
            "heading to vacation with the product packed perfectly, confident traveler ready for adventure"
        ]
    },
    "standard": {
        "name": "📍 Toute l'année",
        "period": "Contenus evergreen",
        "environments": [
            "sleek modern café with minimalist design, natural light through large windows, quality materials and clean lines",
            "stylish urban street with interesting architecture, morning or golden hour light, city life as backdrop",
            "well-designed home interior with intentional details, plants, books, lived-in elegance"
        ],
        "actions": [
            "enjoying a quiet moment with the product, authentic lifestyle scene, genuine and relatable",
            "walking through the city with the product, urban sophistication, everyday elegance",
            "at home with the product integrated naturally, real life beautifully captured"
        ]
    }
}

# =============================================================================
# STYLES VISUELS
# =============================================================================

STYLE_PROMPTS = {
    "editorial_luxe": """VISUAL STYLE - Editorial Luxe:
Cinematic lighting with soft directional shadows creating depth. Shallow depth of field (f/1.8-2.8) with creamy bokeh. Film-like texture with subtle organic grain. Sophisticated color grading - muted tones, lifted blacks, warm shadows. Kinfolk/Cereal magazine aesthetic.
Camera: Sony A7R V, 85mm f/1.4, ISO 100-200, golden hour or soft window light.
Post: Film emulation, subtle clarity on products, warm temperature.""",

    "bright_lifestyle": """VISUAL STYLE - Bright Lifestyle:
Bright, airy natural lighting with even illumination. Clean aesthetic with breathing room. Warm, inviting color temperature. Authentic lifestyle feel - beautiful but real. Instagram-worthy but not overprocessed.
Camera: Natural window light, 35-50mm, f/2.8-4, bright balanced exposure.
Post: Clean whites, natural warmth, genuine skin tones.""",

    "kids_magical": """VISUAL STYLE - Kids Magical:
Soft, dreamy lighting with a touch of magic. Warm golden tones mixed with soft pastels. Gentle bokeh creating a fairy-tale atmosphere. Colors are vibrant but not harsh - think storybook illustration come to life. Whimsical and enchanting.
Camera: Soft diffused light, 50-85mm, f/2.8, bright and airy exposure.
Post: Lifted shadows, enhanced pastels, subtle glow on highlights, magical warmth.""",

    "kids_adventure": """VISUAL STYLE - Kids Adventure:
Dynamic, energetic lighting with bold colors. Bright, saturated tones that pop. Sense of movement and excitement. Fun and engaging without being chaotic. Colors are primary and confident.
Camera: Bright natural or mixed light, 35-50mm, f/4, vivid exposure.
Post: Punchy colors, good contrast, energetic feel, clear and sharp.""",

    "clean_professional": """VISUAL STYLE - Clean Professional:
Clean, even lighting with soft shadows. Organized compositions with intentional negative space. Modern Scandinavian aesthetic. Neutral palette allowing products to stand out. Professional but warm.
Camera: Soft diffused light, 50mm, f/4-5.6, balanced exposure.
Post: Neutral tones, clean whites, subtle contrast, sharp details."""
}

# =============================================================================
# FORMATS PAR PLATEFORME
# =============================================================================

FORMATS = {
    "feed_square": {"ratio": "1:1", "desc": "Feed Instagram carré"},
    "feed_portrait": {"ratio": "4:5", "desc": "Feed Instagram portrait (optimal)"},
    "story": {"ratio": "9:16", "desc": "Story / Reels"},
    "landscape": {"ratio": "16:9", "desc": "Paysage / Cover"}
}

# =============================================================================
# FONCTIONS DE GÉNÉRATION
# =============================================================================

def generate_product_integrity_block():
    """Bloc d'instructions de protection produit."""
    return """⚠️ CRITICAL - PRODUCT INTEGRITY INSTRUCTION:

The product image(s) provided are UNTOUCHABLE PHOTOGRAPHIC REFERENCES.
This is COMPOSITING, not GENERATION.

ABSOLUTE RULES:
✗ DO NOT generate, recreate, or reinterpret the products
✗ DO NOT modify colors, proportions, textures, logos, or ANY detail
✗ DO NOT add or remove any element from the products
✓ USE the exact product image as provided - pixel perfect
✓ ONLY place the products naturally into the scene
✓ Adapt scene lighting to match the products, never the reverse

The products must appear 100% IDENTICAL to the reference images.
Any modification = failure. Any interpretation = failure.

---"""


def get_style_for_universe(universe_key):
    """Retourne le style approprié pour l'univers."""
    style_map = {
        "kids_fairy": "kids_magical",
        "kids_adventure": "kids_adventure",
        "student": "bright_lifestyle",
        "premium": "editorial_luxe",
        "office": "clean_professional",
        "lifestyle": "bright_lifestyle"
    }
    return style_map.get(universe_key, "editorial_luxe")


def generate_prompt(universe_key, marronnier_key, format_key, num_products, index):
    """Génère un prompt unique basé sur les paramètres."""

    universe = UNIVERSES[universe_key]
    marronnier = MARRONNIERS[marronnier_key]
    format_info = FORMATS[format_key]
    style_key = get_style_for_universe(universe_key)
    style_block = STYLE_PROMPTS[style_key]

    # Sélection aléatoire mais reproductible basée sur l'index
    subject = universe["subjects"][index % len(universe["subjects"])]
    mood = universe["moods"][index % len(universe["moods"])]
    environment = marronnier["environments"][index % len(marronnier["environments"])]
    action = marronnier["actions"][index % len(marronnier["actions"])]

    # Instruction multi-produits
    if num_products == 1:
        product_instruction = "Place the product prominently as the hero element of the scene."
    elif num_products == 2:
        product_instruction = "Place both products naturally in the scene - they should complement each other, both clearly visible and logically positioned together."
    else:
        product_instruction = f"Place all {num_products} products in the scene - arrange them as a cohesive collection, each clearly visible and naturally integrated."

    # Construction du prompt
    prompt = f"""{generate_product_integrity_block()}

SCENE: {marronnier['name']} × {universe['name']}
{'=' * 60}

PRODUCT PLACEMENT:
{product_instruction}
Products must be the focal point - sharp, well-lit, unmistakable.

ENVIRONMENT:
{environment}
Color atmosphere: {universe['color_palette']}

SUBJECT:
{subject}

ACTION:
{action}

{style_block}

COMPOSITION:
Format: {format_info['desc']} ({format_info['ratio']})
Products are heroes - clearly visible, perfectly lit, sharp focus.
Human subject provides context, scale, and emotional connection.
Background supports but never competes with products.

MOOD:
{mood}

---
REMINDER: Product images are SACRED. Scene adapts to products, never the reverse.
Period: {marronnier['period']}"""

    return prompt


def generate_10_prompts(universe_key, marronnier_key, num_products):
    """Génère 10 prompts variés avec différents formats."""
    prompts = []

    # Rotation des formats pour variété
    format_rotation = ["feed_portrait", "feed_square", "story", "feed_portrait", "feed_square",
                       "feed_portrait", "story", "feed_square", "feed_portrait", "landscape"]

    for i in range(10):
        prompt = generate_prompt(
            universe_key=universe_key,
            marronnier_key=marronnier_key,
            format_key=format_rotation[i],
            num_products=num_products,
            index=i
        )
        prompts.append({
            "index": i + 1,
            "format": FORMATS[format_rotation[i]]["desc"],
            "ratio": FORMATS[format_rotation[i]]["ratio"],
            "prompt": prompt
        })

    return prompts


def generate_prompt_v2(universe_data, marronnier_data, num_products, index):
    """Génère un prompt avec support des données custom."""

    # Sélection des éléments (avec variation selon l'index)
    subject = universe_data["subjects"][index % len(universe_data["subjects"])]
    mood = universe_data["moods"][index % len(universe_data["moods"])]
    color_palette = universe_data.get("color_palette", "natural, sophisticated tones")

    environment = marronnier_data["environments"][index % len(marronnier_data["environments"])]
    action = marronnier_data["actions"][index % len(marronnier_data["actions"])]

    # Style par défaut
    style_block = STYLE_PROMPTS["editorial_luxe"]

    # Instruction multi-produits
    if num_products == 1:
        product_instruction = "Place the product prominently as the hero element of the scene."
    elif num_products == 2:
        product_instruction = "Place both products naturally in the scene - they should complement each other, both clearly visible and logically positioned together."
    else:
        product_instruction = f"Place all {num_products} products in the scene - arrange them as a cohesive collection, each clearly visible and naturally integrated."

    # Construction du prompt (sans format - sera géré dans le générateur d'images)
    prompt = f"""{generate_product_integrity_block()}

SCENE: {marronnier_data['name']} × {universe_data['name']}
{'=' * 60}

PRODUCT PLACEMENT:
{product_instruction}
Products must be the focal point - sharp, well-lit, unmistakable.

ENVIRONMENT:
{environment}
Color atmosphere: {color_palette}

SUBJECT:
{subject}

ACTION:
{action}

{style_block}

COMPOSITION:
Products are heroes - clearly visible, perfectly lit, sharp focus.
Human subject provides context, scale, and emotional connection.
Background supports but never competes with products.

MOOD:
{mood}

---
REMINDER: Product images are SACRED. Scene adapts to products, never the reverse."""

    return prompt


def generate_10_prompts_v2(universe_key, marronnier_key, num_products, custom_universe=None, custom_marronnier=None):
    """Génère 10 prompts variés (contenu différent, pas de format)."""
    prompts = []

    # Utiliser les données custom ou prédéfinies
    universe_data = custom_universe if custom_universe else UNIVERSES[universe_key]
    marronnier_data = custom_marronnier if custom_marronnier else MARRONNIERS[marronnier_key]

    for i in range(10):
        prompt = generate_prompt_v2(
            universe_data=universe_data,
            marronnier_data=marronnier_data,
            num_products=num_products,
            index=i
        )
        prompts.append({
            "index": i + 1,
            "prompt": prompt
        })

    return prompts


def generate_grid_prompt(universe_key, marronnier_key, num_products, custom_universe=None, custom_marronnier=None):
    """Génère un prompt pour une grille 3x3 de 9 scènes variées."""

    # Utiliser les données custom ou prédéfinies
    universe_data = custom_universe if custom_universe else UNIVERSES[universe_key]
    marronnier_data = custom_marronnier if custom_marronnier else MARRONNIERS[marronnier_key]

    # Collecter tous les éléments disponibles
    subjects = universe_data["subjects"]
    moods = universe_data["moods"]
    color_palette = universe_data.get("color_palette", "natural, sophisticated tones")
    environments = marronnier_data["environments"]
    actions = marronnier_data["actions"]

    # Instruction multi-produits
    if num_products == 1:
        product_instruction = "the same product appears in each cell, always identical"
    else:
        product_instruction = f"the same {num_products} products appear together in each cell, always identical"

    # Construction du prompt grille
    prompt = f"""{generate_product_integrity_block()}

GRID COMPOSITION - 3x3 MOSAIC (9 SCENES)
{'=' * 60}

Create a single image composed of a 3x3 grid (9 equal cells).
Each cell contains a DIFFERENT scene featuring the SAME product(s).

CRITICAL GRID RULES:
- Exactly 9 cells arranged in 3 rows × 3 columns
- Clean white or light grey dividing lines between cells
- Each cell is a complete, independent lifestyle scene
- {product_instruction}
- Maximum variety between cells: different angles, lighting, contexts

PRODUCT INTEGRITY (applies to ALL 9 cells):
The product(s) must appear 100% IDENTICAL in every cell.
NO modification, NO reinterpretation. Pure compositing.

THE 9 SCENES SHOULD VARY IN:

ENVIRONMENTS (mix these across cells):
- {environments[0] if len(environments) > 0 else 'indoor setting'}
- {environments[1] if len(environments) > 1 else 'outdoor setting'}
- {environments[2] if len(environments) > 2 else 'urban setting'}
- Close-up detail shot
- Wide establishing shot
- Morning light scene
- Golden hour scene
- Overhead flat-lay view
- Action/movement scene

SUBJECTS (vary across cells):
- {subjects[0] if len(subjects) > 0 else 'young professional'}
- {subjects[1] if len(subjects) > 1 else 'creative individual'}
- {subjects[2] if len(subjects) > 2 else 'student'}
- Hands-only detail shot (no face)
- Product alone in beautiful setting
- Different ages and styles

VISUAL STYLE:
Cohesive editorial aesthetic across all 9 cells.
Color atmosphere: {color_palette}
Cinematic lighting adapted to each scene.
Magazine-quality photography in every cell.

MOOD ACROSS GRID:
{', '.join(moods)}

Overall feeling: aspirational lifestyle, premium quality, authentic moments.

---
REMINDER: This is ONE image containing 9 cells. Products are SACRED - identical in all cells."""

    return prompt


# =============================================================================
# INTERFACE STREAMLIT
# =============================================================================

# Header
st.markdown('<p class="main-header">🎨 Viquel Prompt Generator</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Prompts adaptés à l\'univers produit et aux marronniers Viquel</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("📦 Configuration")

    # Upload produits
    st.subheader("1. Upload Produits")
    uploaded_files = st.file_uploader(
        "Images produits (1 à 3)",
        type=["jpg", "jpeg", "png", "webp"],
        accept_multiple_files=True,
        help="Upload 1 à 3 produits à mettre en scène"
    )

    if uploaded_files:
        if len(uploaded_files) > 3:
            st.warning("⚠️ Maximum 3 produits. Seuls les 3 premiers seront utilisés.")
            uploaded_files = uploaded_files[:3]

        st.success(f"✓ {len(uploaded_files)} produit(s)")
        cols = st.columns(len(uploaded_files))
        for i, (col, file) in enumerate(zip(cols, uploaded_files)):
            with col:
                img = Image.open(file)
                st.image(img, caption=f"#{i+1}", use_container_width=True)

    st.markdown("---")

    # Sélection univers
    st.subheader("2. Univers Produit")
    universe_options = {k: v["name"] for k, v in UNIVERSES.items()}
    universe_options["custom"] = "✏️ Custom (libre)"

    selected_universe = st.selectbox(
        "Type de produit",
        options=list(universe_options.keys()),
        format_func=lambda x: universe_options[x],
        help="Adapte le ton, les modèles et l'ambiance"
    )

    # Champs custom univers
    custom_universe = None
    if selected_universe == "custom":
        st.markdown("**Décris ton univers :**")
        custom_subject = st.text_area(
            "Sujet / Modèle",
            placeholder="Ex: Une jeune entrepreneure de 28 ans, style décontracté chic, blazer oversize...",
            height=80,
            key="custom_subject"
        )
        custom_mood = st.text_input(
            "Mood / Ambiance",
            placeholder="Ex: moderne, audacieux, inspirant",
            key="custom_mood"
        )
        custom_colors = st.text_input(
            "Palette couleurs",
            placeholder="Ex: tons terreux, terracotta, beige, touches dorées",
            key="custom_colors"
        )
        if custom_subject:
            custom_universe = {
                "name": "✏️ Custom",
                "subjects": [custom_subject],
                "moods": [custom_mood or "authentic, natural, aspirational"],
                "color_palette": custom_colors or "natural tones"
            }
    else:
        st.caption(UNIVERSES[selected_universe]["description"])

    st.markdown("---")

    # Sélection marronnier
    st.subheader("3. Thématique / Saison")
    marronnier_options = {k: f"{v['name']} ({v['period']})" for k, v in MARRONNIERS.items()}
    marronnier_options["custom"] = "✏️ Custom (libre)"

    selected_marronnier = st.selectbox(
        "Période",
        options=list(marronnier_options.keys()),
        format_func=lambda x: marronnier_options[x],
        help="Adapte les décors et actions à la saison"
    )

    # Champs custom marronnier
    custom_marronnier = None
    if selected_marronnier == "custom":
        st.markdown("**Décris ta scène :**")
        custom_environment = st.text_area(
            "Environnement / Décor",
            placeholder="Ex: Terrasse d'un rooftop parisien au coucher du soleil, vue sur les toits...",
            height=80,
            key="custom_env"
        )
        custom_action = st.text_area(
            "Action / Situation",
            placeholder="Ex: En train de prendre des notes dans un carnet, moment de réflexion...",
            height=80,
            key="custom_action"
        )
        if custom_environment:
            custom_marronnier = {
                "name": "✏️ Custom",
                "period": "Custom",
                "environments": [custom_environment],
                "actions": [custom_action or "interacting naturally with the product"]
            }

    st.markdown("---")

    # Bouton génération
    if uploaded_files:
        # Vérifier si les customs sont valides
        can_generate = True
        if selected_universe == "custom" and not custom_universe:
            can_generate = False
            st.warning("⚠️ Décris le sujet/modèle pour l'univers custom")
        if selected_marronnier == "custom" and not custom_marronnier:
            can_generate = False
            st.warning("⚠️ Décris l'environnement pour la thématique custom")

        if can_generate:
            col_btn1, col_btn2 = st.columns(2)

            with col_btn1:
                if st.button("🚀 10 PROMPTS", type="primary", use_container_width=True):
                    st.session_state["prompts"] = generate_10_prompts_v2(
                        universe_key=selected_universe,
                        marronnier_key=selected_marronnier,
                        num_products=len(uploaded_files),
                        custom_universe=custom_universe,
                        custom_marronnier=custom_marronnier
                    )
                    st.session_state["grid_prompt"] = None
                    universe_name = custom_universe["name"] if custom_universe else UNIVERSES[selected_universe]["name"]
                    marronnier_name = custom_marronnier["name"] if custom_marronnier else MARRONNIERS[selected_marronnier]["name"]
                    st.session_state["universe"] = universe_name
                    st.session_state["marronnier"] = marronnier_name
                    st.session_state["num_products"] = len(uploaded_files)

            with col_btn2:
                if st.button("🔲 GRILLE 3×3", type="secondary", use_container_width=True):
                    st.session_state["grid_prompt"] = generate_grid_prompt(
                        universe_key=selected_universe,
                        marronnier_key=selected_marronnier,
                        num_products=len(uploaded_files),
                        custom_universe=custom_universe,
                        custom_marronnier=custom_marronnier
                    )
                    st.session_state["prompts"] = None
                    universe_name = custom_universe["name"] if custom_universe else UNIVERSES[selected_universe]["name"]
                    marronnier_name = custom_marronnier["name"] if custom_marronnier else MARRONNIERS[selected_marronnier]["name"]
                    st.session_state["universe"] = universe_name
                    st.session_state["marronnier"] = marronnier_name
                    st.session_state["num_products"] = len(uploaded_files)
    else:
        st.info("👆 Upload des images pour commencer")


# Contenu principal

# Affichage du prompt GRILLE
if st.session_state.get("grid_prompt"):
    st.success(f"🔲 **Prompt Grille 3×3** | {st.session_state['universe']} × {st.session_state['marronnier']} | {st.session_state['num_products']} produit(s)")
    st.markdown("---")

    st.markdown("### 🔲 Prompt Grille (9 scènes en 1 image)")
    st.code(st.session_state["grid_prompt"], language=None)

    st.download_button(
        "📥 Télécharger le prompt grille",
        st.session_state["grid_prompt"],
        file_name="viquel_grid_prompt.txt",
        mime="text/plain",
        use_container_width=True
    )

# Affichage des 10 PROMPTS
elif st.session_state.get("prompts"):

    # Résumé
    st.success(f"✨ **10 prompts générés** | {st.session_state['universe']} × {st.session_state['marronnier']} | {st.session_state['num_products']} produit(s)")
    st.markdown("---")

    # Affichage des prompts
    for item in st.session_state["prompts"]:
        with st.expander(f"**Prompt #{item['index']}**", expanded=(item['index'] == 1)):
            st.code(item["prompt"], language=None)
            st.download_button(
                f"📥 Télécharger #{item['index']}",
                item["prompt"],
                file_name=f"viquel_prompt_{item['index']}.txt",
                mime="text/plain",
                key=f"dl_{item['index']}"
            )

    st.markdown("---")

    # Export complet
    st.subheader("📦 Export Complet")

    col_a, col_b = st.columns(2)

    all_prompts_text = "\n\n".join([
        f"{'='*80}\nPROMPT {p['index']}/10\n{'='*80}\n\n{p['prompt']}"
        for p in st.session_state["prompts"]
    ])

    with col_a:
        st.download_button(
            "📥 Télécharger tout (.txt)",
            all_prompts_text,
            file_name=f"viquel_prompts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col_b:
        prompts_json = json.dumps(st.session_state["prompts"], indent=2, ensure_ascii=False)
        st.download_button(
            "📥 Télécharger tout (.json)",
            prompts_json,
            file_name=f"viquel_prompts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )

else:
    # État initial
    st.markdown("""
    ## 🎯 Comment ça marche

    1. **Upload** tes images produits (1 à 3 max)
    2. **Choisis l'univers** qui correspond au produit
    3. **Choisis la thématique** saisonnière ou evergreen
    4. **Génère** 10 prompts variés et adaptés
    5. **Copie-colle** dans ton générateur d'images
    """)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🎨 Univers disponibles")
        for key, uni in UNIVERSES.items():
            st.markdown(f"**{uni['name']}**")
            st.caption(uni['description'])

    with col2:
        st.markdown("### 📅 Marronniers Viquel")
        for key, mar in MARRONNIERS.items():
            st.markdown(f"**{mar['name']}**")
            st.caption(mar['period'])

# Footer
st.markdown("---")
st.caption("Viquel Prompt Generator v2.0 | Univers × Marronniers × Multi-produits")
