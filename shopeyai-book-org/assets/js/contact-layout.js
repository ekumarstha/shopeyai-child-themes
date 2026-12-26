/* Book Store Org: contact -> left info column, right form (2 col).
 *
 * Live markup (saas/contact-form block render.php):
 *   .saas-contact-form
 *     h2.saas-contact-form__heading
 *     p.saas-contact-form__description
 *     .saas-contact-form__layout
 *       form.saas-contact-form__form
 *       aside.saas-contact-form__aside > img + ul.saas-contact-form__info > li cards
 * The old script climbed from the form looking for a container whose
 * direct children split into heading / info / form; here info (aside)
 * is nested inside __layout beside the form, so infoChildren was
 * empty and it bailed -- info cards stayed a row on top, form below.
 *
 * Fix: handle the known markup directly (tag + reorder aside before
 * form), plus a sibling-blocks fallback (separate contact-info block
 * next to the contact-form block in one section). CSS in book-org.css
 * also lays this out with :has() alone if this script never runs.
 * Mobile stacks info above form. */
(function () {
	'use strict';

	function tagNative(block) {
		var layout = block.querySelector(':scope > .saas-contact-form__layout') ||
			block.querySelector('.saas-contact-form__layout');
		var form = block.querySelector('form.saas-contact-form__form, form');
		var aside = block.querySelector('.saas-contact-form__aside');
		if (!layout || !form || !aside) {
			return false;
		}
		// Info left, form right in DOM order too (screen readers/tab).
		if (aside.parentElement === layout && form.parentElement === layout &&
				(form.compareDocumentPosition(aside) & Node.DOCUMENT_POSITION_FOLLOWING)) {
			layout.insertBefore(aside, form);
		}
		block.classList.add('bo-contact-section');
		layout.classList.add('bo-contact-layout', 'bo-contact-layout-native');
		aside.classList.add('bo-contact-info-col');
		form.classList.add('bo-contact-form-col');
		Array.prototype.forEach.call(
			block.querySelectorAll(':scope > h1, :scope > h2, :scope > p'),
			function (el) { el.classList.add('bo-contact-heading'); }
		);
		return true;
	}

	function tagSiblings(form) {
		// Separate info block + form block sharing a section ancestor.
		var node = form;
		while (node.parentElement && node.parentElement.tagName !== 'BODY') {
			var parent = node.parentElement;
			var info = parent.querySelector(
				':scope > .saas-contact-info, :scope > [class*="contact-info"]'
			);
			var formBlock = null;
			Array.prototype.forEach.call(parent.children, function (child) {
				if (child.contains(form) && child !== info) {
					formBlock = child;
				}
			});
			if (info && formBlock && info !== formBlock) {
				if (parent.querySelector('.bo-contact-layout')) {
					return true;
				}
				var layout = document.createElement('div');
				layout.className = 'bo-contact-layout';
				info.classList.add('bo-contact-info-col');
				formBlock.classList.add('bo-contact-form-col');
				parent.insertBefore(layout, info);
				layout.appendChild(info);
				layout.appendChild(formBlock);
				parent.classList.add('bo-contact-section');
				Array.prototype.forEach.call(parent.children, function (child) {
					if (/^H[1-6]$/.test(child.tagName) || child.tagName === 'P') {
						child.classList.add('bo-contact-heading');
					}
				});
				return true;
			}
			if (parent.tagName === 'MAIN') {
				break;
			}
			node = parent;
		}
		return false;
	}

	function init() {
		var done = false;
		Array.prototype.forEach.call(
			document.querySelectorAll('main .saas-contact-form'),
			function (block) { done = tagNative(block) || done; }
		);
		if (done) {
			return;
		}
		var form = document.querySelector(
			'main form.saas-contact-form__form, main [class*="saas-contact"] form, main form'
		);
		if (form && !form.closest('.bo-contact-layout')) {
			tagSiblings(form);
		}
	}

	if (document.readyState === 'loading') {
		document.addEventListener('DOMContentLoaded', init);
	} else {
		init();
	}
})();
