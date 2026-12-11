(() => {
  const preferenceKey = "worthtrail.site-language";

  function saveLanguage(language) {
    try {
      localStorage.setItem(preferenceKey, language);
      return true;
    } catch {
      return false;
    }
  }

  function preferredLanguage() {
    try {
      return localStorage.getItem(preferenceKey);
    } catch {
      return null;
    }
  }

  function siteLanguage(locale) {
    const [language, firstSubtag] = locale.toLowerCase().split("-");
    if (language === "zh") {
      return ["hant", "tw", "hk", "mo"].includes(firstSubtag) ? "zh-Hant" : "zh-Hans";
    }
    if (language === "pt") return "pt-PT";
    if (language === "nb" || language === "nn") return "no";
    return language;
  }

  document.addEventListener("click", (event) => {
    const link = event.target.closest("a[data-site-language]");
    if (link) saveLanguage(link.dataset.siteLanguage);
  });

  // Only the unprefixed homepage is an automatic entry point.
  if (location.pathname !== "/") return;

  const entry = new URL(location.href);
  if (entry.searchParams.get("lang") === "en") {
    if (saveLanguage("en")) {
      entry.searchParams.delete("lang");
      history.replaceState(history.state, "", entry.href);
    }
    return;
  }

  // The existing hreflang links define the published language destinations.
  const alternatives = new Map(
    Array.from(document.querySelectorAll('link[rel="alternate"][hreflang]:not([hreflang="x-default"])'),
      (link) => [link.hreflang, new URL(link.href).pathname])
  );
  const browserLanguages = navigator.languages?.length ? navigator.languages : [navigator.language || ""];
  const destination = alternatives.get(preferredLanguage()) ||
    browserLanguages.map(siteLanguage).map((language) => alternatives.get(language)).find(Boolean);
  if (destination && destination !== entry.pathname) {
    entry.pathname = destination;
    location.replace(entry.href);
  }
})();
