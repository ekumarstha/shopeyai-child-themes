# Shopeyai Child Themes

One WordPress child theme per Shopeyai website-type template,
all children of **Shopeyai Storefront** (`saas-storefront`).
Owners see and select them in **Appearance > Themes** (with
preview screenshot); each template's live demo site runs the
same child theme, so the frontend preview matches what a user
gets when they select that theme. Sports Modern keeps its
existing child theme `myecommercey-sports` (own repo).

| Theme slug | Name | Website type | Live demo | Plan |
|---|---|---|---|---|
| `shopeyai-general-modern` | Shopeyai Modern General Store | General Store | https://generalmodern.shopeyai.com/ | Free |
| `shopeyai-fashion-modern` | Shopeyai Modern Fashion | Fashion | https://fashionmodern.shopeyai.com/ | Premium |
| `shopeyai-grocery-modern` | Shopeyai Modern Grocery Store | Grocery | https://grocerymodern.shopeyai.com/ | Free |
| `shopeyai-digital-modern` | Shopeyai Modern Digital Products | Digital Products | https://digitalmodern.shopeyai.com/ | Free |
| `shopeyai-general-classic` | Shopeyai Classic General Store | General Store | https://generalclassic.shopeyai.com/ | Free |
| `shopeyai-fashion-luxury` | Shopeyai Luxury Fashion | Fashion | https://fashionluxury.shopeyai.com/ | Premium |
| `shopeyai-general-bold` | Shopeyai Bold General Store | General Store | https://generalbold.shopeyai.com/ | Free |
| `shopeyai-fashion-minimal` | Shopeyai Minimal Fashion | Fashion | https://fashionminimal.shopeyai.com/ | Free |
| `shopeyai-grocery-fresh` | Shopeyai Fresh Market Grocery | Grocery | https://groceryfresh.shopeyai.com/ | Free |
| `shopeyai-digital-creator` | Shopeyai Creator Digital Store | Digital Products | https://digitalcreator.shopeyai.com/ | Free |
| `shopeyai-electronics-modern` | Shopeyai Modern Electronics Store | Electronics Store | https://electronicsmodern.shopeyai.com/ | Free |
| `shopeyai-electronics-classic` | Shopeyai Classic Electronics Store | Electronics Store | https://electronicsclassic.shopeyai.com/ | Free |
| `shopeyai-electronics-bold` | Shopeyai Bold Electronics Store | Electronics Store | https://electronicsbold.shopeyai.com/ | Premium |
| `shopeyai-beauty-modern` | Shopeyai Modern Beauty Store | Beauty Store | https://beautymodern.shopeyai.com/ | Free |
| `shopeyai-beauty-classic` | Shopeyai Classic Beauty Store | Beauty Store | https://beautyclassic.shopeyai.com/ | Free |
| `shopeyai-beauty-bold` | Shopeyai Bold Beauty Store | Beauty Store | https://beautybold.shopeyai.com/ | Premium |
| `shopeyai-jewelry-modern` | Shopeyai Modern Jewelry Store | Jewelry Store | https://jewelrymodern.shopeyai.com/ | Free |
| `shopeyai-jewelry-classic` | Shopeyai Classic Jewelry Store | Jewelry Store | https://jewelryclassic.shopeyai.com/ | Free |
| `shopeyai-jewelry-bold` | Shopeyai Bold Jewelry Store | Jewelry Store | https://jewelrybold.shopeyai.com/ | Premium |
| `shopeyai-furniture-modern` | Shopeyai Modern Furniture Store | Furniture Store | https://furnituremodern.shopeyai.com/ | Free |
| `shopeyai-furniture-classic` | Shopeyai Classic Furniture Store | Furniture Store | https://furnitureclassic.shopeyai.com/ | Free |
| `shopeyai-furniture-bold` | Shopeyai Bold Furniture Store | Furniture Store | https://furniturebold.shopeyai.com/ | Premium |
| `shopeyai-pet-modern` | Shopeyai Modern Pet Supplies | Pet Supplies | https://petmodern.shopeyai.com/ | Free |
| `shopeyai-pet-classic` | Shopeyai Classic Pet Supplies | Pet Supplies | https://petclassic.shopeyai.com/ | Free |
| `shopeyai-pet-bold` | Shopeyai Bold Pet Supplies | Pet Supplies | https://petbold.shopeyai.com/ | Premium |
| `shopeyai-health-modern` | Shopeyai Modern Health & Wellness | Health & Wellness | https://healthmodern.shopeyai.com/ | Free |
| `shopeyai-health-classic` | Shopeyai Classic Health & Wellness | Health & Wellness | https://healthclassic.shopeyai.com/ | Free |
| `shopeyai-health-bold` | Shopeyai Bold Health & Wellness | Health & Wellness | https://healthbold.shopeyai.com/ | Premium |
| `shopeyai-gift-modern` | Shopeyai Modern Gift Store | Gift Shop | https://giftmodern.shopeyai.com/ | Free |
| `shopeyai-gift-classic` | Shopeyai Classic Gift Store | Gift Shop | https://giftclassic.shopeyai.com/ | Free |
| `shopeyai-gift-bold` | Shopeyai Bold Gift Store | Gift Shop | https://giftbold.shopeyai.com/ | Premium |
| `shopeyai-home-modern` | Shopeyai Modern Home & Garden | Home & Garden | https://homemodern.shopeyai.com/ | Free |
| `shopeyai-home-classic` | Shopeyai Classic Home & Garden | Home & Garden | https://homeclassic.shopeyai.com/ | Free |
| `shopeyai-home-bold` | Shopeyai Bold Home & Garden | Home & Garden | https://homebold.shopeyai.com/ | Premium |
| `shopeyai-book-modern` | Shopeyai Modern Book Store | Book Store | https://bookmodern.shopeyai.com/ | Free |
| `shopeyai-book-classic` | Shopeyai Classic Book Store | Book Store | https://bookclassic.shopeyai.com/ | Free |
| `shopeyai-book-bold` | Shopeyai Bold Book Store | Book Store | https://bookbold.shopeyai.com/ | Premium |
| `shopeyai-auto-modern` | Shopeyai Modern Auto Parts | Auto Parts | https://automodern.shopeyai.com/ | Free |
| `shopeyai-auto-classic` | Shopeyai Classic Auto Parts | Auto Parts | https://autoclassic.shopeyai.com/ | Free |
| `shopeyai-auto-bold` | Shopeyai Bold Auto Parts | Auto Parts | https://autobold.shopeyai.com/ | Premium |
| `shopeyai-grocery-classic` | Shopeyai Classic Grocery Store | Grocery | https://groceryclassic.shopeyai.com/ | Free |
| `shopeyai-digital-classic` | Shopeyai Classic Digital Products | Digital Products | https://digitalclassic.shopeyai.com/ | Free |
| `shopeyai-sports-classic` | Shopeyai Classic Sports | Sports | https://sportsclassic.shopeyai.com/ | Free |
| `shopeyai-sports-bold` | Shopeyai Bold Sports | Sports | https://sportsbold.shopeyai.com/ | Premium |

## How they are built

Design data comes from the Manager template packages
(`ecommerce-saas-manager/templates/<id>/`): palette/fonts ->
`theme.json`, `parts/` header/footer, homepage pattern,
real demo screenshot `screenshot.png` (captured from the live
demo into `assets/screenshots/`, see
`tools/capture_screenshots.py`). Regenerate after editing a
template package:

    python3 tools/generate.py

## Deploy (dev first, then live)

1. Network Admin > Themes > Add New > Upload each
   `shopeyai-<template>-<version>.zip`, then **Network Enable**
   every child theme (parent Storefront must stay enabled).
2. Deploy Shopeyai Storefront with the child-theme allowlist
   and Manager with the template -> child theme mapping.
3. New stores provision on their template's child theme;
   existing owners can switch in Appearance > Themes;
   refresh template demo sites so demos run the child theme.
