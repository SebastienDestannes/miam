(function () {

  function enhanceRichtext() {
    document.querySelectorAll(".richtext").forEach((container) => {
      const paragraphs = [...container.querySelectorAll("p")];
      let gallery = null;

      paragraphs.forEach((p) => {
        const img = p.querySelector("img.richtext-image");
        const isEmpty = !p.textContent.trim() && !img;

        if (isEmpty) {
          p.remove();
          return;
        }

        if (img) {
          p.classList.add("rt-img");
          // Créer ou réutiliser une galerie
          if (!gallery) {
            gallery = document.createElement("div");
            gallery.className = "richtext-gallery";
            p.before(gallery);
          }
          gallery.appendChild(p);
        } else {
          // Texte normal : on ferme la galerie en cours
          gallery = null;
        }
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", enhanceRichtext);
  } else {
    enhanceRichtext();
  }

  const dropdowns = document.querySelectorAll('.nav-dropdown');

  function closeAll(except) {
    dropdowns.forEach(dd => {
      if (dd === except) return;
      dd.classList.remove('is-open');
      const btn = dd.querySelector('.nav-toggle');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    });
  }

  dropdowns.forEach(dd => {
    const btn = dd.querySelector('.nav-toggle');
    const menu = dd.querySelector('.nav-submenu');
    if (!btn || !menu) return;

    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      const isOpen = dd.classList.contains('is-open');
      closeAll(dd);
      dd.classList.toggle('is-open', !isOpen);
      btn.setAttribute('aria-expanded', String(!isOpen));
    });

    // clique dans le menu : laisse faire le lien, mais évite la fermeture instant
    menu.addEventListener('click', (e) => e.stopPropagation());
  });

  document.addEventListener('click', () => closeAll(null));

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeAll(null);
  });



})();
