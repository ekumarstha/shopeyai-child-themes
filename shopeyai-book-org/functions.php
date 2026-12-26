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

define( 'SHOPEYAI_BOOK_ORG_VERSION', '1.0.37' );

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

	wp_enqueue_script(
		'shopeyai-book-org-hero-slider',
		get_stylesheet_directory_uri() . '/assets/js/hero-slider.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
	);

	// Donate section: tag DB-edited homepage markup as a card.
	wp_enqueue_script(
		'shopeyai-book-org-donate-card',
		get_stylesheet_directory_uri() . '/assets/js/donate-card.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
	);

	// Contact section: left info column, right form (mobile stacks).
	wp_enqueue_script(
		'shopeyai-book-org-contact-layout',
		get_stylesheet_directory_uri() . '/assets/js/contact-layout.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
	);
	wp_enqueue_script(
		'shopeyai-book-org-cart-feedback',
		get_stylesheet_directory_uri() . '/assets/js/cart-feedback.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
	);
	wp_enqueue_script(
		'shopeyai-book-org-category-header',
		get_stylesheet_directory_uri() . '/assets/js/category-header.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
	);
	wp_enqueue_script(
		'shopeyai-book-org-sticky-header',
		get_stylesheet_directory_uri() . '/assets/js/sticky-header.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
	);
	wp_enqueue_script(
		'shopeyai-book-org-testimonial-fix',
		get_stylesheet_directory_uri() . '/assets/js/testimonial-fix.js',
		array(),
		SHOPEYAI_BOOK_ORG_VERSION,
		true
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

/**
 * Grid button must actually add to cart when purchasable.
 */
function shopeyai_book_org_loop_add_to_cart_link( $link, $product ) {
	if ( ! $product || ! $product->is_purchasable() || ! $product->is_in_stock() ) {
		return $link;
	}
	$url = $product->add_to_cart_url();
	return sprintf(
		'<a href="%s" data-quantity="1" class="button product_type_%s add_to_cart_button ajax_add_to_cart bo-add-to-cart" data-product_id="%d" data-product_sku="%s" aria-label="%s" rel="nofollow">%s</a>',
		esc_url( $url ),
		esc_attr( $product->get_type() ),
		absint( $product->get_id() ),
		esc_attr( $product->get_sku() ),
		esc_attr( sprintf( __( 'Add %s to your cart', 'shopeyai-book-org' ), $product->get_name() ) ),
		esc_html__( 'Add to cart', 'shopeyai-book-org' )
	);
}
add_filter( 'woocommerce_loop_add_to_cart_link', 'shopeyai_book_org_loop_add_to_cart_link', 20, 2 );
