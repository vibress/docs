'use strict';
// Progressive enhancement: all pages remain reachable when JavaScript is disabled.
const search = document.querySelector('[data-search]');
if (search) {
  const input = search.querySelector('input');
  const results = search.querySelector('ul');
  const status = search.querySelector('[role="status"]');
  const items = Array.from(results.querySelectorAll('li'));
  const normalize = value => value.normalize('NFKC').toLowerCase().replace(/[\u064B-\u065F\u0670\u0640]/gu, '').trim();
  search.hidden = false;
  input.addEventListener('input', () => {
    const terms = normalize(input.value).split(/\s+/u).filter(Boolean);
    let count = 0;
    for (const item of items) {
      const match = terms.every(term => normalize(item.textContent).includes(term));
      item.hidden = !match;
      if (match) count += 1;
    }
    results.hidden = terms.length === 0 || count === 0;
    status.textContent = terms.length === 0 ? '' : count === 0 ? status.dataset.empty : `${status.dataset.result}: ${count}`;
  });
}
