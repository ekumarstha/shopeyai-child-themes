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
| `shopeyai-restaurant-modern` | Shopeyai Modern Restaurant | Restaurant | https://restaurantmodern.shopeyai.com/ | Free |
| `shopeyai-fashion-modern` | Shopeyai Modern Fashion | Fashion | https://fashionmodern.shopeyai.com/ | Premium |
| `shopeyai-grocery-modern` | Shopeyai Modern Grocery Store | Grocery | https://grocerymodern.shopeyai.com/ | Free |
| `shopeyai-digital-modern` | Shopeyai Modern Digital Products | Digital Products | https://digitalmodern.shopeyai.com/ | Free |
| `shopeyai-general-classic` | Shopeyai Classic General Store | General Store | https://generalclassic.shopeyai.com/ | Free |
| `shopeyai-restaurant-traditional` | Shopeyai Traditional Restaurant | Restaurant | https://restauranttraditional.shopeyai.com/ | Free |
| `shopeyai-fashion-luxury` | Shopeyai Luxury Fashion | Fashion | https://fashionluxury.shopeyai.com/ | Premium |
| `shopeyai-indian-restaurant` | Shopeyai Indian Restaurant | Restaurant | https://indianrestaurant.shopeyai.com/ | Free |
| `shopeyai-pizza-restaurant` | Shopeyai Pizza Restaurant | Restaurant | https://pizzarestaurant.shopeyai.com/ | Free |
| `shopeyai-general-bold` | Shopeyai Bold General Store | General Store | https://generalbold.shopeyai.com/ | Free |
| `shopeyai-restaurant-elegant` | Shopeyai Elegant Restaurant | Restaurant | https://restaurantelegant.shopeyai.com/ | Premium |
| `shopeyai-fashion-minimal` | Shopeyai Minimal Fashion | Fashion | https://fashionminimal.shopeyai.com/ | Free |
| `shopeyai-grocery-fresh` | Shopeyai Fresh Market Grocery | Grocery | https://groceryfresh.shopeyai.com/ | Free |
| `shopeyai-digital-creator` | Shopeyai Creator Digital Store | Digital Products | https://digitalcreator.shopeyai.com/ | Free |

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
