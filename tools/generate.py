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

Usage: python3 tools/generate.py [path-to-manager-templates-dir]
Re-running regenerates every theme folder in place (version stays as
set below; bump VERSION when shipping changes).
"""
import json
import os
import shutil
import sys

VERSION = "1.0.6"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "..", "ecommerce-saas-manager", "templates"
)
SKIP = {"sports-modern"}  # already myecommercey-sports child theme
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
    rows = []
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

        for part in ("header", "footer"):
            src = os.path.join(pkg, "parts", part + ".html")
            if os.path.isfile(src):
                shutil.copyfile(src, os.path.join(out, "parts", part + ".html"))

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

        screenshot(os.path.join(out, "screenshot.png"), name, type_label, pal, slug)
        rows.append((slug, name, type_label, demo, premium))
        print("generated", slug)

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
        "| Theme slug | Name | Website type | Live demo | Plan |",
        "|---|---|---|---|---|",
    ]
    for slug, name, type_label, demo, premium in rows:
        readme.append(
            "| `%s` | %s | %s | %s | %s |"
            % (slug, name, type_label, demo, "Premium" if premium else "Free")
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
    ]
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write("\n".join(readme))
    print("themes:", len(rows))


if __name__ == "__main__":
    main()
