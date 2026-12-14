(function() {
  'use strict';

  const STORAGE_KEY = 'preferred-code-language';

  function readPreferredLang() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function savePreferredLang(langKey) {
    try {
      localStorage.setItem(STORAGE_KEY, langKey);
    } catch (e) {
      // Ignore storage quota / privacy mode errors
    }
  }

  function extractLangKey(languageId) {
    if (!languageId) return null;
    const match = languageId.match(/^lang-([a-z0-9]+)/i);
    return match ? match[1].toLowerCase() : null;
  }

  // Initialize all code tabs on the page
  function initCodeTabs() {
    const codeTabContainers = document.querySelectorAll('.code-tabs');

    codeTabContainers.forEach(container => {
      // Save language preference when user clicks a tab
      const labels = container.querySelectorAll('.tab-labels label');
      labels.forEach(label => {
        label.addEventListener('click', function() {
          const langKey = extractLangKey(label.getAttribute('for'));
          if (langKey) {
            savePreferredLang(langKey);
          }
        });
      });
    });

    // Load user's preferred language
    loadPreferredLanguage();

    // Hide non-Gemini AI solution cards in the UI
    filterAiSolutions();

    // Fit AI solution headers to a single line
    fitAiSolutionHeaders();
  }

  // Load user's preferred language from localStorage
  function loadPreferredLanguage() {
    const preferredLang = readPreferredLang();
    if (!preferredLang) return;

    // Match exact language key in each tab container (avoid matching lang-cpp when preferredLang is "c")
    const containers = document.querySelectorAll('.code-tabs');
    containers.forEach(container => {
      const exactMatch =
        container.querySelector(`input[id="lang-${preferredLang}"]`) ||
        container.querySelector(`input[id^="lang-${preferredLang}-"]`);
      if (exactMatch) {
        exactMatch.checked = true;
      }
    });
  }

  function filterAiSolutions() {
    const cards = Array.from(document.querySelectorAll('.ai-solution-card'));
    if (cards.length === 0) return;

    const isGeminiCard = (card) => {
      const badge = card.querySelector('.ai-model-badge');
      const text = (badge ? badge.textContent : card.textContent || '').toLowerCase();
      return text.includes('gemini');
    };

    const geminiCards = cards.filter(isGeminiCard);
    // Only hide legacy non-Gemini cards when a Gemini solution card is also present
    if (geminiCards.length > 0) {
      cards.forEach(card => {
        if (!isGeminiCard(card)) {
          card.style.display = 'none';
        }
      });
    }

    const separators = document.querySelectorAll('.ai-solution-separator, hr.ai-solution-separator');
    separators.forEach(sep => {
      const prev = sep.previousElementSibling;
      const next = sep.nextElementSibling;
      const prevHidden = prev && prev.classList && prev.classList.contains('ai-solution-card') && prev.style.display === 'none';
      const nextHidden = next && next.classList && next.classList.contains('ai-solution-card') && next.style.display === 'none';
      if (prevHidden || nextHidden) {
        sep.style.display = 'none';
      }
    });
  }

  function fitAiSolutionHeaders() {
    const targets = Array.from(document.querySelectorAll('h2, h3'))
      .filter(el => (el.textContent || '').toLowerCase().includes('ai-generated solution'));
    if (!targets.length) return;

    targets.forEach(el => {
      if (!el.dataset.originalFontSize) {
        const computed = window.getComputedStyle(el);
        el.dataset.originalFontSize = computed.fontSize;
      }
      el.style.whiteSpace = 'nowrap';
      el.style.overflow = 'hidden';
      el.style.textOverflow = 'clip';
      const minSize = 12;
      let size = parseFloat(el.dataset.originalFontSize);
      el.style.fontSize = `${size}px`;

      while (el.scrollWidth > el.clientWidth && size > minSize) {
        size -= 0.5;
        el.style.fontSize = `${size}px`;
      }
    });
  }

  let resizeTimer = null;
  window.addEventListener('resize', () => {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(() => {
      fitAiSolutionHeaders();
    }, 120);
  });

  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initCodeTabs);
  } else {
    initCodeTabs();
  }
})();
