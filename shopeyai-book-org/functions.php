<?php
/**
 * Book Store Org — child theme of Shopeyai Storefront.
 *
 * Generic book store / organization design: this template's
 * palette/fonts (theme.json), header/footer parts and homepage
 * pattern match the book-org template package in the Manager repo
 * (templates/book-org/), a public catalog template any Book Store
 * user can select. Edit the Manager template package and this
 * theme together (tools/generate.py skips this hand-maintained
 * theme during regeneration).
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'SHOPEYAI_BOOK_ORG_VERSION', '1.0.9' );

/**
 * Enqueue parent base style + this child's design layer.
 *
 * The parent enqueues get_stylesheet_uri() (this child's style.css
 * when the child is active), so the parent's own style.css base
 * layer must be enqueued explicitly here, before the child layer.
 */
function shopeyai_book_org_enqueue_assets() {
	wp_enqueue_style(
		'shopeyai-book-org-parent',
		get_template_directory_uri() . '/style.css',
		array( 'saas-storefront-bootstrap' ),
		SHOPEYAI_BOOK_ORG_VERSION
	);

	wp_enqueue_style(
		'shopeyai-book-org',
		get_stylesheet_directory_uri() . '/assets/css/book-org.css',
		array( 'saas-storefront-custom', 'shopeyai-book-org-parent' ),
		SHOPEYAI_BOOK_ORG_VERSION
	);

	// Header search icon toggle. Loaded in <head> (small, no deps) so
	// it can flag JS availability before paint and avoid a flash of
	// the inline search row; init itself waits for DOMContentLoaded.
	wp_enqueue_script(
		'shopeyai-book-org-search-toggle',
		get_stylesheet_directory_uri() . '/assets/js/search-toggle.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		false
	);
}
add_action( 'wp_enqueue_scripts', 'shopeyai_book_org_enqueue_assets', 6 );

/**
 * Body classes so the child CSS scopes to this theme only and the
 * per-template CSS convention (body.saas-template-{id}) keeps working
 * when an owner selects this theme on an existing store.
 */
function shopeyai_book_org_body_class( $classes ) {
	$classes[] = 'shopeyai-book-org';
	$classes[] = 'saas-template-book-org';
	return $classes;
}
add_filter( 'body_class', 'shopeyai_book_org_body_class' );

/**
 * Editor styles: child layer in the block editor canvas too.
 */
function shopeyai_book_org_editor_styles() {
	add_editor_style( 'assets/css/book-org.css' );
}
add_action( 'after_setup_theme', 'shopeyai_book_org_editor_styles' );

/**
 * Dynamic footer copyright: year + site name (generic).
 */
function shopeyai_book_org_copyright_shortcode() {
	return esc_html( sprintf( '© %s %s. All rights reserved.', gmdate( 'Y' ), get_bloginfo( 'name' ) ) );
}
add_shortcode( 'bo_copyright', 'shopeyai_book_org_copyright_shortcode' );

/**
 * Product button label: always "Add to cart" (generic).
 *
 * WooCommerce shows "View product" / "Read more" for products that
 * are not purchasable yet (e.g. eBooks awaiting a price/download).
 * This theme keeps one clear label on cards and single product pages;
 * the button still links to the product page until it is purchasable.
 */
function shopeyai_book_org_add_to_cart_text() {
	return __( 'Add to cart', 'shopeyai-book-org' );
}
add_filter( 'woocommerce_product_add_to_cart_text', 'shopeyai_book_org_add_to_cart_text' );
add_filter( 'woocommerce_product_single_add_to_cart_text', 'shopeyai_book_org_add_to_cart_text' );
