#!/usr/bin/env python3
"""Generate Shopeyai child themes (one per website-type template).

Source of truth for design data stays in the Manager template packages
(../ecommerce-saas-manager/templates/<id>/): palette + fonts come from
styles/global-styles.json, header/footer from parts/, the homepage
pattern from patterns/homepage.html. This script turns each package
into a real WordPress child theme of Shopeyai Storefront
(saas-storefront) so owners see/select it in Appearance > Themes and
the demo site for that template runs the same theme users can pick.

Sports Modern already has its child theme (myecommercey-sports, own
repo) and is skipped here.

Book Store Org (shopeyai-book-org, package templates/book-org/ in
Manager) IS in registry.json / the public catalog so any Book Store
user can select it, but its theme folder is hand-maintained (custom
design layer); regeneration neither rebuilds nor deletes it, and it
is excluded from the header-design assignment so existing templates
keep their header designs (book-org pins header-16).

Usage: python3 tools/generate.py [path-to-manager-templates-dir]
Re-running regenerates every theme folder in place (version stays as
set below; bump VERSION when shipping changes).

Header designs (Phase 2B): every template gets one of the 50
Storefront header designs (header-01..header-50, CSS in the parent
theme scoped .is-style-header-XX). Assignment: t = global template
index in catalog type order below (j = catalog/registry order
within the type), header_index = (t * 7) % 50, slug
header-(index+1). The Manager template manifest records the same
slug as header_style. Header parts are normalized to the full
Storefront structure (announcement text preserved from the
template package; brand | search pill | account/wishlist/cart,
social row, menu row; no tagline) carrying the assigned class, so
regeneration never loses the design or reintroduces the old
simple header. Sports Modern (myecommercey-sports repo) is t=12
-> header-35 and is applied in that repo.

Screenshots: real demo captures in assets/screenshots/<slug>.png
(tools/capture_screenshots.py, all 45 demos) are copied to each
theme's screenshot.png. Missing captures fall back to a palette
placeholder AND are reported; set SHOPEYAI_REQUIRE_REAL_SCREENSHOTS=1
to fail generation until every capture exists (no placeholders).
"""
import json
import os
import re
import shutil
import sys

VERSION = "1.0.8"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "..", "ecommerce-saas-manager", "templates"
)
SKIP = {"sports-modern", "book-org"}  # sports: own repo; book-org: hand-maintained
TYPE_LABELS = {
    "general": "General Store",
    "fashion": "Fashion",
    "grocery": "Grocery",
    "digital": "Digital Products",
    "sports": "Sports",
    "electronics": "Electronics Store",
    "beauty": "Beauty Store",
    "jewelry": "Jewelry Store",
    "furniture": "Furniture Store",
    "pet-supplies": "Pet Supplies",
    "health-wellness": "Health & Wellness",
    "gift": "Gift Shop",
    "home-garden": "Home & Garden",
    "book": "Book Store",
    "auto-parts": "Auto Parts",
}

# Catalog type order for the header-design assignment (Phase 2B).
TYPE_ORDER = [
    "general", "fashion", "grocery", "digital", "sports",
    "electronics", "beauty", "jewelry", "furniture", "pet-supplies",
    "health-wellness", "gift", "home-garden", "book", "auto-parts",
]


def header_assignments(registry):
    """template id -> header-XX slug. t = index in catalog type
    order (registry order within each type); (t * 7) % 50 spreads
    the 45 templates over distinct designs."""
    ordered = sorted(
        (pair for pair in enumerate(registry["templates"])
         if pair[1]["id"] != "book-org"),
        key=lambda pair: (
            TYPE_ORDER.index(pair[1]["website_type"])
            if pair[1]["website_type"] in TYPE_ORDER else len(TYPE_ORDER),
            pair[0],
        ),
    )
    return {
        tpl["id"]: "header-%02d" % ((t * 7) % 50 + 1)
        for t, (_i, tpl) in enumerate(ordered)
    }


# Canonical full header structure (mirrors Storefront
# parts/header.html). {announcement} keeps the template package's
# announcement text; {header} is the assigned design class.
HEADER_TEMPLATE = """<!-- wp:saas/announcement-bar {"text":"{announcement}","backgroundColor":"secondary","textColor":"background","align":"full"} /-->

<!-- wp:group {"align":"full","className":"saas-site-header is-style-{header}","style":{"spacing":{"padding":{"top":"var:preset|spacing|40","bottom":"var:preset|spacing|40"}}},"backgroundColor":"background","layout":{"type":"constrained"}} -->
<div class="wp-block-group alignfull saas-site-header is-style-{header} has-background-background-color has-background" style="padding-top:var(--wp--preset--spacing--40);padding-bottom:var(--wp--preset--spacing--40)"><!-- wp:group {"align":"wide","className":"saas-header-main","layout":{"type":"flex","flexWrap":"wrap","justifyContent":"space-between","verticalAlignment":"center"}} -->
<div class="wp-block-group alignwide saas-header-main"><!-- wp:group {"className":"saas-header-brand","layout":{"type":"flex","flexWrap":"nowrap","verticalAlignment":"center"}} -->
<div class="wp-block-group saas-header-brand"><!-- wp:site-logo {"width":56} /-->

<!-- wp:group {"className":"saas-header-brand-text","layout":{"type":"constrained"}} -->
<div class="wp-block-group saas-header-brand-text"><!-- wp:site-title {"level":0} /--></div>
<!-- /wp:group --></div>
<!-- /wp:group -->

<!-- wp:group {"className":"saas-header-search","layout":{"type":"constrained"}} -->
<div class="wp-block-group saas-header-search"><!-- wp:saas/product-search {"variant":"pill","placeholder":"Search for products, brands...","buttonText":""} /--></div>
<!-- /wp:group -->

<!-- wp:group {"className":"saas-header-actions","layout":{"type":"flex","flexWrap":"nowrap","verticalAlignment":"center"}} -->
<div class="wp-block-group saas-header-actions"><!-- wp:saas/account-icon {"showLabel":true,"label":"Account","loginLabel":"Account"} /-->

<!-- wp:saas/wishlist-icon {"showLabel":true} /-->

<!-- wp:saas/cart-icon {"showLabel":true} /--></div>
<!-- /wp:group --></div>
<!-- /wp:group -->

<!-- wp:group {"align":"wide","className":"saas-header-social","layout":{"type":"flex","flexWrap":"nowrap","justifyContent":"right"}} -->
<div class="wp-block-group alignwide saas-header-social"><!-- wp:saas/social-links {"title":""} /--></div>
<!-- /wp:group -->

<!-- wp:group {"align":"wide","className":"saas-header-menu","layout":{"type":"flex","flexWrap":"nowrap","justifyContent":"center","verticalAlignment":"center"}} -->
<div class="wp-block-group alignwide saas-header-menu"><!-- wp:navigation {"overlayMenu":"mobile","layout":{"type":"flex","flexWrap":"nowrap","justifyContent":"center","verticalAlignment":"center"}} -->
<!-- wp:navigation-link {"label":"Home","url":"/"} /-->
<!-- wp:navigation-link {"label":"Shop","url":"/shop/"} /-->
<!-- wp:navigation-link {"label":"Categories","url":"/product-categories/"} /-->
<!-- wp:navigation-link {"label":"New Arrivals","url":"/shop/?orderby=date"} /-->
<!-- wp:navigation-link {"label":"Best Sellers","url":"/shop/"} /-->
<!-- wp:navigation-link {"label":"Sale","url":"/shop/?on_sale=1","className":"saas-menu-sale"} /-->
<!-- /wp:navigation --></div>
<!-- /wp:group --></div>
<!-- /wp:group -->
"""


def render_header(source_html, header_slug):
    """Normalized header part: full structure + assigned design
    class, announcement text preserved from the source part."""
    text = "Free shipping on qualifying orders"
    match = re.search(r'announcement-bar\s+(\{.*?\})\s*/-->', source_html or "")
    if match:
        try:
            text = json.loads(match.group(1)).get("text") or text
        except ValueError:
            pass
    return HEADER_TEMPLATE.replace(
        "{announcement}", json.dumps(text, ensure_ascii=False)[1:-1]
    ).replace("{header}", header_slug)


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def screenshot(path, name, type_label, pal, slug=None):
    """Real demo-store screenshot (1200x900) from
    assets/screenshots/<slug>.png when captured (see
    tools/capture_screenshots.py); palette placeholder only as
    fallback when no capture exists."""
    if slug:
        real = os.path.join(ROOT, "assets", "screenshots", slug + ".png")
        if os.path.isfile(real):
            shutil.copyfile(real, path)
            return
    from PIL import Image, ImageDraw, ImageFont

    W, H = 1200, 900
    bg = hex_rgb(pal.get("background", "#ffffff"))
    primary = hex_rgb(pal.get("primary", "#0b4f9c"))
    secondary = hex_rgb(pal.get("secondary", "#062a5e"))
    accent = hex_rgb(pal.get("accent", "#ffc400"))
    surface = hex_rgb(pal.get("surface", "#f4f6fb"))
    text = hex_rgb(pal.get("text", "#102344"))
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    reg = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    # Header bar + announcement strip.
    d.rectangle([0, 0, W, 34], fill=accent)
    d.rectangle([0, 34, W, 128], fill=secondary)
    d.ellipse([48, 52, 110, 114], fill=accent)
    d.rounded_rectangle([140, 72, 420, 96], 12, fill=(255, 255, 255))
    for i in range(4):
        x = 620 + i * 130
        d.rounded_rectangle([x, 74, x + 92, 94], 10, fill=(255, 255, 255))
    # Hero.
    d.rounded_rectangle([48, 168, W - 48, 500], 28, fill=primary)
    d.ellipse([W - 430, 150, W - 60, 520], fill=accent)
    d.rounded_rectangle([96, 232, 640, 276], 14, fill=(255, 255, 255))
    d.rounded_rectangle([96, 300, 540, 332], 12, fill=(255, 255, 255))
    d.rounded_rectangle([96, 372, 330, 432], 30, fill=accent)
    # Product cards.
    for i in range(4):
        x = 48 + i * 282
        d.rounded_rectangle([x, 544, x + 258, 742], 20, fill=surface, outline=primary, width=3)
        d.rounded_rectangle([x + 24, 568, x + 234, 652], 14, fill=primary)
        d.rounded_rectangle([x + 24, 672, x + 180, 694], 8, fill=text)
        d.rounded_rectangle([x + 24, 704, x + 110, 724], 8, fill=accent)
    # Name plate.
    d.rectangle([0, H - 118, W, H], fill=secondary)
    title = name.replace("Shopeyai ", "", 1)
    d.text((48, H - 96), title, font=ImageFont.truetype(bold, 44), fill=(255, 255, 255))
    d.text(
        (50, H - 40),
        type_label + "  ·  Shopeyai child theme",
        font=ImageFont.truetype(reg, 26),
        fill=accent,
    )
    img.save(path, "PNG")


def php_string(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")


def main():
    registry = json.load(open(os.path.join(TEMPLATES, "registry.json")))
    headers = header_assignments(registry)
    rows = []
    placeholders = []
    for tpl in registry["templates"]:
        tid = tpl["id"]
        if tid in SKIP:
            continue
        pkg = os.path.join(TEMPLATES, tid)
        manifest = json.load(open(os.path.join(pkg, "manifest.json")))
        styles = json.load(open(os.path.join(pkg, "styles", "global-styles.json")))
        pal = {
            e["slug"]: e["color"]
            for e in styles.get("settings", {}).get("color", {}).get("palette", [])
        }
        slug = "shopeyai-" + tid
        name = tpl["name"]
        type_label = TYPE_LABELS.get(tpl["website_type"], tpl["website_type"].title())
        demo = "https://" + tid.replace("-", "") + ".shopeyai.com/"
        premium = bool(tpl.get("plan", {}).get("premium"))
        out = os.path.join(ROOT, slug)
        if os.path.isdir(out):
            shutil.rmtree(out)
        os.makedirs(os.path.join(out, "assets", "css"))
        os.makedirs(os.path.join(out, "parts"))
        os.makedirs(os.path.join(out, "patterns"))

        desc = (
            "%s website-type child theme for Shopeyai stores (%s). "
            "Child theme of Shopeyai Storefront with this template's "
            "colors, fonts, header, footer and homepage pattern. "
            '<a href="%s" target="_blank" rel="noopener">View Demo</a> '
            "and select it in Appearance > Themes.%s"
            % (type_label, name, demo, " Premium template." if premium else "")
        )
        with open(os.path.join(out, "style.css"), "w") as f:
            f.write(
                "/*\n"
                "Theme Name: %s\n"
                "Theme URI: %s\n"
                "Author: Shopeyai\n"
                "Author URI: https://shopeyai.com/\n"
                "Description: %s\n"
                "Version: %s\n"
                "Requires at least: 6.5\n"
                "Tested up to: 6.8\n"
                "Requires PHP: 7.4\n"
                "License: GNU General Public License v2 or later\n"
                "License URI: https://www.gnu.org/licenses/gpl-2.0.html\n"
                "Text Domain: %s\n"
                "Template: saas-storefront\n"
                "Tags: e-commerce, full-site-editing, block-patterns, custom-colors, custom-logo, custom-menu, featured-images, %s, woocommerce\n"
                "*/\n\n"
                "/* Design layer lives in assets/css/%s.css (enqueued by\n"
                "   functions.php after the parent Storefront styles).\n"
                "   Bootstrap 5 CDN is loaded by the parent theme. */\n"
                % (name, demo, desc, VERSION, slug, tpl["website_type"], tid)
            )

        theme_json = {
            "$schema": "https://schemas.wp.org/trunk/theme.json",
            "version": 3,
            "settings": styles.get("settings", {}),
            "styles": styles.get("styles", {}),
        }
        with open(os.path.join(out, "theme.json"), "w") as f:
            json.dump(theme_json, f, indent=2)
            f.write("\n")

        fn = slug.replace("-", "_")
        const = fn.upper() + "_VERSION"
        with open(os.path.join(out, "functions.php"), "w") as f:
            f.write(
                """<?php
/**
 * %s — child theme of Shopeyai Storefront.
 *
 * %s website-type design: this template's palette/fonts
 * (theme.json), header/footer parts and homepage pattern, matching
 * the %s template package and its live demo (%s).
 * Generated by tools/generate.py in the shopeyai-child-themes repo;
 * edit the Manager template package, then regenerate.
 */

if ( ! defined( 'ABSPATH' ) ) {
\texit;
}

define( '%s', '%s' );

/**
 * Enqueue parent base style + this child's design layer.
 *
 * The parent enqueues get_stylesheet_uri() (this child's style.css
 * when the child is active), so the parent's own style.css base
 * layer must be enqueued explicitly here, before the child layer.
 */
function %s_enqueue_assets() {
\twp_enqueue_style(
\t\t'%s-parent',
\t\tget_template_directory_uri() . '/style.css',
\t\tarray( 'saas-storefront-bootstrap' ),
\t\t%s
\t);

\twp_enqueue_style(
\t\t'%s',
\t\tget_stylesheet_directory_uri() . '/assets/css/%s.css',
\t\tarray( 'saas-storefront-custom', '%s-parent' ),
\t\t%s
\t);
}
add_action( 'wp_enqueue_scripts', '%s_enqueue_assets', 6 );

/**
 * Body classes so the child CSS scopes to this theme only and the
 * per-template CSS convention (body.saas-template-{id}) keeps working
 * when an owner selects this theme on an existing store.
 */
function %s_body_class( $classes ) {
\t$classes[] = '%s';
\t$classes[] = 'saas-template-%s';
\treturn $classes;
}
add_filter( 'body_class', '%s_body_class' );

/**
 * Editor styles: child layer in the block editor canvas too.
 */
function %s_editor_styles() {
\tadd_editor_style( 'assets/css/%s.css' );
}
add_action( 'after_setup_theme', '%s_editor_styles' );
"""
                % (
                    name, type_label, tid, demo, const, VERSION,
                    fn, slug, const, slug, tid, slug, const, fn,
                    fn, slug, tid, fn, fn, tid, fn,
                )
            )

        # Child design layer: palette-preset driven so per-store Global
        # Styles / Global tab colors still win over the theme defaults.
        with open(os.path.join(out, "assets", "css", tid + ".css"), "w") as f:
            f.write(
                """/*
 * %s design layer (child of Shopeyai Storefront).
 * Colors reference the Global Styles presets from theme.json, so a
 * store's own branding (Global tab / Site Editor styles) overrides
 * these defaults without editing the theme.
 */

body.saas-template-%s .saas-announcement-bar {
\tbackground: var(--wp--preset--color--primary);
\tcolor: #fff;
}

body.saas-template-%s .saas-site-header {
\tborder-bottom: 3px solid var(--wp--preset--color--accent);
}

body.saas-template-%s .saas-site-footer {
\tborder-top: 3px solid var(--wp--preset--color--accent);
}

body.saas-template-%s .wp-block-button__link:hover,
body.saas-template-%s button[type="submit"]:hover {
\tbackground: var(--wp--preset--color--secondary);
\tcolor: #fff;
}

body.saas-template-%s a:hover {
\tcolor: var(--wp--preset--color--accent);
}
"""
                % (name, tid, tid, tid, tid, tid, tid)
            )

        # Header: normalized full structure + assigned design class
        # (announcement text preserved); footer copied as packaged.
        header_src = os.path.join(pkg, "parts", "header.html")
        source_html = open(header_src).read() if os.path.isfile(header_src) else ""
        with open(os.path.join(out, "parts", "header.html"), "w") as f:
            f.write(render_header(source_html, headers[tid]))
        footer_src = os.path.join(pkg, "parts", "footer.html")
        if os.path.isfile(footer_src):
            shutil.copyfile(footer_src, os.path.join(out, "parts", "footer.html"))

        # Homepage pattern from the template package (placeholder
        # business name becomes the store's own site title text).
        homepage = os.path.join(pkg, "patterns", "homepage.html")
        if os.path.isfile(homepage):
            html = open(homepage).read().replace("{{business_name}}", name)
            with open(os.path.join(out, "patterns", "homepage.php"), "w") as f:
                f.write(
                    "<?php\n"
                    "/**\n"
                    " * Title: %s Homepage\n"
                    " * Slug: %s/homepage\n"
                    " * Categories: featured, %s\n"
                    " * Description: Homepage sections for the %s design, same as its live demo (%s).\n"
                    " */\n"
                    "?>\n%s" % (name, slug, tpl["website_type"], name, demo, html)
                )

        if not os.path.isfile(os.path.join(ROOT, "assets", "screenshots", slug + ".png")):
            placeholders.append(slug)
        screenshot(os.path.join(out, "screenshot.png"), name, type_label, pal, slug)
        rows.append((slug, name, type_label, demo, premium, headers[tid]))
        print("generated", slug, headers[tid])

    readme = [
        "# Shopeyai Child Themes",
        "",
        "One WordPress child theme per Shopeyai website-type template,",
        "all children of **Shopeyai Storefront** (`saas-storefront`).",
        "Owners see and select them in **Appearance > Themes** (with",
        "preview screenshot); each template's live demo site runs the",
        "same child theme, so the frontend preview matches what a user",
        "gets when they select that theme. Sports Modern keeps its",
        "existing child theme `myecommercey-sports` (own repo).",
        "",
        "| Theme slug | Name | Website type | Live demo | Plan | Header design |",
        "|---|---|---|---|---|---|",
    ]
    for slug, name, type_label, demo, premium, header in rows:
        readme.append(
            "| `%s` | %s | %s | %s | %s | `%s` |"
            % (slug, name, type_label, demo, "Premium" if premium else "Free", header)
        )
    readme += [
        "",
        "## How they are built",
        "",
        "Design data comes from the Manager template packages",
        "(`ecommerce-saas-manager/templates/<id>/`): palette/fonts ->",
        "`theme.json`, `parts/` header/footer, homepage pattern,",
        "real demo screenshot `screenshot.png` (captured from the live",
        "demo into `assets/screenshots/`, see",
        "`tools/capture_screenshots.py`). Regenerate after editing a",
        "template package:",
        "",
        "    python3 tools/generate.py",
        "",
        "## Header designs (50)",
        "",
        "Each template carries one of the 50 Storefront header/menu",
        "designs (`header-01`..`header-50`, table above; Sports Modern",
        "in `myecommercey-sports` is `header-35`). The class",
        "`is-style-header-XX` sits on the header group in",
        "`parts/header.html`; design CSS lives in the parent Storefront",
        "theme (preset colors, so each palette recolors its design).",
        "Assignment: global template index `t` in catalog type order,",
        "`header_index = (t * 7) % 50`; the Manager manifest records",
        "the same slug as `header_style`. Owners can switch designs in",
        "Settings > General > Header Style or via the header group's",
        "Additional CSS class in the Site Editor.",
        "",
        "## Real demo screenshots (no placeholders)",
        "",
        "Theme `screenshot.png` must be a real capture of the template",
        "demo homepage, never a palette placeholder, so the landing /",
        "theme picker shows the actual ready template. After the demo",
        "sites exist (or after any header/design change):",
        "",
        "    python3 tools/capture_screenshots.py --check   # list missing",
        "    python3 tools/capture_screenshots.py           # capture all 45",
        "    SHOPEYAI_REQUIRE_REAL_SCREENSHOTS=1 python3 tools/generate.py",
        "",
        "Capture covers all 45 demos (44 here + Sports Modern, whose",
        "capture also lands in `../myecommercey-sports/screenshot.png`),",
        "validates status/size/content, and generation fails under the",
        "env flag until every capture exists. Then bump `VERSION` in",
        "`tools/generate.py`, repackage the ZIPs, and redeploy.",
        "",
        "## Deploy (dev first, then live)",
        "",
        "1. Network Admin > Themes > Add New > Upload each",
        "   `shopeyai-<template>-<version>.zip`, then **Network Enable**",
        "   every child theme (parent Storefront must stay enabled).",
        "2. Deploy Shopeyai Storefront with the child-theme allowlist",
        "   and Manager with the template -> child theme mapping.",
        "3. New stores provision on their template's child theme;",
        "   existing owners can switch in Appearance > Themes;",
        "   refresh template demo sites so demos run the child theme.",
        "",
        "## Book Store Org (public catalog, hand-maintained theme)",
        "",
        "`shopeyai-book-org` (Book Store Org, v1.0.0) is a generic",
        "book store / organization template in the public catalog",
        "(`templates/book-org/` in the Manager repo, Book Store type),",
        "so any user can select it in template selection. Its theme",
        "folder is hand-maintained; regeneration skips it and excludes",
        "it from header-design assignment (pins header-16) so existing",
        "templates keep their designs. Deploy: Network Admin > Themes",
        "> Add New > Upload `shopeyai-book-org-1.0.0.zip`, Network",
        "Enable; owners select it in Appearance > Themes or onboarding.",
        "",
    ]
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write("\n".join(readme))
    print("themes:", len(rows))
    if placeholders:
        print("WARNING palette-placeholder screenshots (no real demo "
              "capture yet):", ", ".join(placeholders))
        print("Run: python3 tools/capture_screenshots.py")
        if os.environ.get("SHOPEYAI_REQUIRE_REAL_SCREENSHOTS"):
            sys.exit("FAIL: %d placeholder screenshots remain" % len(placeholders))


if __name__ == "__main__":
    main()
