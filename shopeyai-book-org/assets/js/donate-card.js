/**
 * Book Store Org — Donate section card.
 *
 * Homepage Donate sections are often edited in the Site Editor / page
 * editor, so the live markup may not carry the theme's bo-donate-*
 * classes (plain group, pale background, left-aligned heading).
 * Find the "Donate" / "Donate us" heading inside <main>, climb to the
 * group/section that also holds its text + button, and tag it so the
 * stylesheet can render it as a centered maroon/gold card.
 * Header/footer Donate buttons are never touched.
 */
(function () {
	'use strict';

	function tagDonateSection() {
		var main = document.querySelector('main');
		if (!main) {
			return;
		}
		var headings = main.querySelectorAll('h1, h2, h3');
		for (var i = 0; i < headings.length; i++) {
			var text = (headings[i].textContent || '').trim().toLowerCase();
			if (text !== 'donate' && text !== 'donate us') {
				continue;
			}
			var node = headings[i].parentElement;
			var card = null;
			while (node && node !== main) {
				if (
					(node.classList.contains('wp-block-group') ||
						node.tagName === 'SECTION') &&
					node.querySelector('p') &&
					node.querySelector('.wp-block-button__link, a.wp-element-button')
				) {
					card = node;
					// Keep climbing one level if a wrapping group only
					// contains this card (section > inner box pattern).
					var parent = node.parentElement;
					if (
						parent &&
						parent !== main &&
						(parent.classList.contains('wp-block-group') ||
							parent.tagName === 'SECTION') &&
						parent.querySelectorAll('h1, h2, h3').length === 1
					) {
						card = parent;
					}
					break;
				}
				node = node.parentElement;
			}
			if (card) {
				card.classList.add('bo-donate-card-live');
				headings[i].classList.add('bo-donate-card-title');
			}
		}
	}

	if (document.readyState === 'loading') {
		document.addEventListener('DOMContentLoaded', tagDonateSection);
	} else {
		tagDonateSection();
	}
})();
