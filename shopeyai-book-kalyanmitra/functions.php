<?php
/**
 * Kalyanmitra Book Store — child theme of Shopeyai Storefront.
 *
 * Custom client design for Kalyanmitra Digital Center: this
 * template's palette/fonts (theme.json), header/footer parts and
 * homepage pattern, matching the book-kalyanmitra template package
 * in the Manager repo (templates/book-kalyanmitra/). Client-specific:
 * not in the public 45-template catalog, assign to
 * kalyanmitra.shopeyai.com only. Edit the Manager template package
 * and this theme together (tools/generate.py only regenerates the
 * catalog templates in registry.json).
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'SHOPEYAI_BOOK_KALYANMITRA_VERSION', '1.0.0' );

/**
 * Enqueue parent base style + this child's design layer.
 *
 * The parent enqueues get_stylesheet_uri() (this child's style.css
 * when the child is active), so the parent's own style.css base
 * layer must be enqueued explicitly here, before the child layer.
 */
function shopeyai_book_kalyanmitra_enqueue_assets() {
	wp_enqueue_style(
		'shopeyai-book-kalyanmitra-parent',
		get_template_directory_uri() . '/style.css',
		array( 'saas-storefront-bootstrap' ),
		SHOPEYAI_BOOK_KALYANMITRA_VERSION
	);

	wp_enqueue_style(
		'shopeyai-book-kalyanmitra',
		get_stylesheet_directory_uri() . '/assets/css/book-kalyanmitra.css',
		array( 'saas-storefront-custom', 'shopeyai-book-kalyanmitra-parent' ),
		SHOPEYAI_BOOK_KALYANMITRA_VERSION
	);
}
add_action( 'wp_enqueue_scripts', 'shopeyai_book_kalyanmitra_enqueue_assets', 6 );

/**
 * Body classes so the child CSS scopes to this theme only and the
 * per-template CSS convention (body.saas-template-{id}) keeps working
 * when an owner selects this theme on an existing store.
 */
function shopeyai_book_kalyanmitra_body_class( $classes ) {
	$classes[] = 'shopeyai-book-kalyanmitra';
	$classes[] = 'saas-template-book-kalyanmitra';
	return $classes;
}
add_filter( 'body_class', 'shopeyai_book_kalyanmitra_body_class' );

/**
 * Editor styles: child layer in the block editor canvas too.
 */
function shopeyai_book_kalyanmitra_editor_styles() {
	add_editor_style( 'assets/css/book-kalyanmitra.css' );
}
add_action( 'after_setup_theme', 'shopeyai_book_kalyanmitra_editor_styles' );
