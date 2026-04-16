(function () {
  function startCarousel(root) {
    const slides = Array.from(root.querySelectorAll(".carousel__slide"));
    if (slides.length <= 1) return;

    const interval = Number(root.dataset.interval || 2000);
    let idx = slides.findIndex(s => s.classList.contains("is-active"));
    if (idx < 0) idx = 0;

    function show(i) {
      slides[idx].classList.remove("is-active");
      idx = i;
      slides[idx].classList.add("is-active");
    }

    let timer = setInterval(() => show((idx + 1) % slides.length), interval);

    root.addEventListener("mouseenter", () => clearInterval(timer));
    root.addEventListener("mouseleave", () => {
      timer = setInterval(() => show((idx + 1) % slides.length), interval);
    });

    document.addEventListener("visibilitychange", () => {
      clearInterval(timer);
      if (!document.hidden) {
        timer = setInterval(() => show((idx + 1) % slides.length), interval);
      }
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".carousel").forEach(startCarousel);
  });
})();
