/**
 * Book Store Org — header search icon toggle.
 *
 * Collapses the header search form to a magnifier icon button in the
 * header actions row; clicking it slides open a search box row below
 * the header main row. Works with the theme header part and with a
 * Site Editor (DB) header override: it finds the existing search form
 * wherever it sits, moves it into a panel, and injects the toggle.
 * Without JS the search form stays visible as before.
 */
(function () {
	'use strict';

	// Runs in <head>: mark JS availability before first paint so CSS
	// can hide the inline search row without a flash.
	document.documentElement.classList.add('bo-search-js');

	var SEARCH_ICON =
		'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" ' +
		'stroke="currentColor" stroke-width="2.2" stroke-linecap="round" ' +
		'aria-hidden="true" focusable="false">' +
		'<circle cx="11" cy="11" r="7"></circle>' +
		'<line x1="16.5" y1="16.5" x2="21" y2="21"></line></svg>';

	function findSearch() {
		var el = document.querySelector(
			'.saas-site-header .saas-header-search, header .saas-header-search, .saas-header-search'
		);
		if (el) {
			return el;
		}
		// Fallback: any header search form.
		var form = document.querySelector(
			'header form[role="search"], .saas-site-header form[role="search"], ' +
			'header form input[type="search"], .saas-site-header form input[type="search"]'
		);
		if (!form) {
			return null;
		}
		return form.tagName === 'FORM' ? form : form.closest('form');
	}

	function init() {
		var search = findSearch();
		if (!search || search.closest('.bo-search-panel')) {
			return;
		}
		var headerMain =
			search.closest('.saas-header-main') ||
			document.querySelector('.saas-header-main');
		var actions =
			document.querySelector('.saas-header-actions') ||
			(headerMain && headerMain.querySelector('.wp-block-buttons')) ||
			headerMain;
		if (!actions) {
			return; // Nowhere sensible for the icon: leave search as-is.
		}

		// Panel row below the header main row.
		var panel = document.createElement('div');
		panel.className = 'bo-search-panel';
		panel.id = 'bo-search-panel';
		panel.hidden = true;

		var inner = document.createElement('div');
		inner.className = 'bo-search-panel-inner';
		panel.appendChild(inner);
		inner.appendChild(search);

		var closeBtn = document.createElement('button');
		closeBtn.type = 'button';
		closeBtn.className = 'bo-search-close';
		closeBtn.setAttribute('aria-label', 'Close search');
		closeBtn.innerHTML = '&times;';
		inner.appendChild(closeBtn);

		if (headerMain && headerMain.parentNode) {
			headerMain.parentNode.insertBefore(panel, headerMain.nextSibling);
		} else if (actions.parentNode) {
			actions.parentNode.insertBefore(panel, actions.nextSibling);
		}

		// Icon toggle, first in the actions row (before account/cart).
		var toggle = document.createElement('button');
		toggle.type = 'button';
		toggle.className = 'bo-search-toggle';
		toggle.setAttribute('aria-label', 'Search');
		toggle.setAttribute('aria-expanded', 'false');
		toggle.setAttribute('aria-controls', panel.id);
		toggle.innerHTML = SEARCH_ICON;
		actions.insertBefore(toggle, actions.firstChild);

		var input = search.querySelector(
			'input[type="search"], input[type="text"], input:not([type])'
		);
		var open = false;

		function setOpen(next, focusTarget) {
			open = next;
			toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
			toggle.classList.toggle('is-open', open);
			if (open) {
				panel.hidden = false;
				// Next frame so the slide-down transition runs.
				window.requestAnimationFrame(function () {
					panel.classList.add('is-open');
					if (input) {
						input.focus();
					}
				});
			} else {
				panel.classList.remove('is-open');
				window.setTimeout(function () {
					if (!open) {
						panel.hidden = true;
					}
				}, 260);
				if (focusTarget) {
					focusTarget.focus();
				}
			}
		}

		toggle.addEventListener('click', function () {
			setOpen(!open, toggle);
		});
		closeBtn.addEventListener('click', function () {
			setOpen(false, toggle);
		});
		document.addEventListener('keydown', function (event) {
			if (open && (event.key === 'Escape' || event.key === 'Esc')) {
				setOpen(false, toggle);
			}
		});
		document.addEventListener('click', function (event) {
			if (
				open &&
				!panel.contains(event.target) &&
				!toggle.contains(event.target)
			) {
				setOpen(false, null);
			}
		});
	}

	if (document.readyState === 'loading') {
		document.addEventListener('DOMContentLoaded', init);
	} else {
		init();
	}
})();
