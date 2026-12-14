(function() {
  'use strict';

  const STORAGE_KEY = 'theme-preference';
  const DARK_MODE_CLASS = 'dark-mode';
  const LIGHT_MODE_CLASS = 'light-mode';

  function getSavedTheme() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function saveTheme(theme) {
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch (e) {
      // Ignore storage quota / privacy mode errors
    }
  }

  // Get initial theme from localStorage or system preference
  function getInitialTheme() {
    const savedTheme = getSavedTheme();
    if (savedTheme === 'dark' || savedTheme === 'light') {
      return savedTheme;
    }
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }

  // Apply theme immediately to <html> (prevents flash before <body> parses) and sync <body>
  function applyTheme(theme) {
    const targetClass = theme === 'dark' ? DARK_MODE_CLASS : LIGHT_MODE_CLASS;
    const root = document.documentElement;
    if (root) {
      root.classList.remove(DARK_MODE_CLASS, LIGHT_MODE_CLASS);
      root.classList.add(targetClass);
    }
    if (document.body) {
      document.body.classList.remove(DARK_MODE_CLASS, LIGHT_MODE_CLASS);
      document.body.classList.add(targetClass);
    }
  }

  // Toggle theme
  function toggleTheme() {
    const currentTheme = getSavedTheme() || getInitialTheme();
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    saveTheme(newTheme);
    applyTheme(newTheme);
  }

  // Apply theme synchronously in <head> before first paint
  const initialTheme = getInitialTheme();
  applyTheme(initialTheme);

  // Sync body class and bind toggle button when DOM is ready
  document.addEventListener('DOMContentLoaded', function() {
    applyTheme(getInitialTheme());
    const toggleButton = document.getElementById('dark-mode-toggle');
    if (toggleButton) {
      toggleButton.addEventListener('click', toggleTheme);
    }
  });

  // Listen for system theme changes
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function(e) {
    if (!getSavedTheme()) {
      applyTheme(e.matches ? 'dark' : 'light');
    }
  });
})();
