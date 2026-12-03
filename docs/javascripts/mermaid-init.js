/* Renderiza diagramas Mermaid e re-renderiza ao trocar o tema claro/escuro. */
(function () {
  function isDark() {
    return document.body.getAttribute("data-md-color-scheme") === "slate";
  }

  function render() {
    if (!window.mermaid) return;
    mermaid.initialize({
      startOnLoad: false,
      securityLevel: "loose",
      theme: isDark() ? "dark" : "default",
      flowchart: { htmlLabels: true, curve: "basis", useMaxWidth: true },
      fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    });

    document.querySelectorAll(".mermaid").forEach(function (el) {
      if (!el.dataset.src) el.dataset.src = el.textContent;
      el.removeAttribute("data-processed");
      el.innerHTML = el.dataset.src;
    });

    mermaid.run({ querySelector: ".mermaid" }).catch(function () {
      /* diagrama inválido: mantém o texto original */
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", render);
  } else {
    render();
  }

  // Troca de tema (paleta) -> re-render
  document.addEventListener("DOMContentLoaded", function () {
    new MutationObserver(function (mutations) {
      if (mutations.some(function (m) { return m.attributeName === "data-md-color-scheme"; })) {
        render();
      }
    }).observe(document.body, { attributes: true });
  });
})();
