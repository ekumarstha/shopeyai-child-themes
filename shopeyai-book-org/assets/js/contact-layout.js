/* Book Store Org: contact section -> left info column, right form.
   The contact block renders heading, info cards row, then form.
   Restructure into a two-column layout (CSS grid in book-org.css);
   mobile stacks info above form. Works with DB-overridden markup
   as long as the contact form + info cards exist. */
(function () {
	'use strict';

	function init() {
		var form = document.querySelector(
			'main form.saas-contact-form__form, main [class*="saas-contact"] form'
		);
		if (!form || form.closest('.bo-contact-layout')) {
			return;
		}

		// Climb to the container that also holds the heading/info cards.
		var node = form;
		var container = null;
		while (node.parentElement && node.parentElement.tagName !== 'MAIN' &&
				node.parentElement.tagName !== 'BODY') {
			var parent = node.parentElement;
			if (parent.querySelector('h1, h2') &&
					(parent.querySelector('[class*="info"]') ||
					 parent.children.length > 2)) {
				container = parent;
				break;
			}
			node = parent;
		}
		if (!container) {
			return;
		}

		// Direct children: heading/intro stay on top; the child holding
		// the form goes right; other content children (info cards) left.
		var formChild = null;
		var infoChildren = [];
		Array.prototype.forEach.call(container.children, function (child) {
			if (child.contains(form)) {
				formChild = child;
			} else if (/^H[1-6]$/.test(child.tagName) ||
					(child.tagName === 'P' && !child.querySelector('[class*="card"], [class*="info"]'))) {
				child.classList.add('bo-contact-heading');
			} else {
				infoChildren.push(child);
			}
		});
		if (!formChild || !infoChildren.length) {
			return;
		}

		var layout = document.createElement('div');
		layout.className = 'bo-contact-layout';
		var infoCol = document.createElement('div');
		infoCol.className = 'bo-contact-info-col';
		var formCol = document.createElement('div');
		formCol.className = 'bo-contact-form-col';

		infoChildren.forEach(function (child) { infoCol.appendChild(child); });
		formCol.appendChild(formChild);
		layout.appendChild(infoCol);
		layout.appendChild(formCol);
		container.appendChild(layout);
		container.classList.add('bo-contact-section');
	}

	if (document.readyState === 'loading') {
		document.addEventListener('DOMContentLoaded', init);
	} else {
		init();
	}
})();
