// The same as in https://histeriagamedev.com/: each scene fades in and settles from a zoom while its text comes up, and only the videos on screen play.
(() => {
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const more = document.getElementById("more");
  const toggle = document.querySelector(".motion");
  const scenes = [...document.querySelectorAll(".scene")].map(element => ({
    element,
    media: element.firstElementChild,
    section: document.getElementById(element.dataset.for),
  }));
  let paused = false, queued = false;

  const ease = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };

  function update() {
    queued = false;
    const height = innerHeight;
    const over = more.getBoundingClientRect().top <= 0;  // The last section hides every scene.
    // How far each scene has arrived: it is all there before its section reaches the top.
    const arrived = scenes.map(({ section }, i) => {
      if (!i) return 1;
      const top = section.getBoundingClientRect().top / height;
      return ease((0.8 - top) / 0.45);
    });
    let moving = false;
    scenes.forEach(({ element, media, section }, i) => {
      const covered = i + 1 < scenes.length && arrived[i + 1] >= 1;
      const visible = arrived[i] > 0 && !covered && !over;
      element.style.visibility = visible ? "visible" : "hidden";
      element.style.opacity = arrived[i];
      if (!calm.matches && visible) {
        const zoom = i ? 1 + 0.35 * (1 - ease((0.8 - section.getBoundingClientRect().top / height) / 0.8))
                       : 1 + 0.35 * Math.min(1, scrollY / height);
        media.style.transform = `scale(${zoom.toFixed(4)})`;
      }
      if (media.tagName !== "VIDEO") return;
      moving ||= visible;
      if (visible && !paused) { if (media.paused) media.play().catch(() => {}); }
      else if (!media.paused) media.pause();
      // The next video starts loading one game ahead.
      if (media.preload === "none" && i && scenes[i - 1].section.getBoundingClientRect().top < height * 0.9) {
        media.preload = "auto";
        media.load();
      }
    });
    toggle.hidden = !moving;
  }

  function queue() {
    if (!queued) { queued = true; requestAnimationFrame(update); }
  }

  toggle.addEventListener("click", () => {
    paused = !paused;
    toggle.classList.toggle("paused", paused);
    toggle.setAttribute("aria-label", paused ? toggle.dataset.play : toggle.dataset.pause);
    update();
  });
  addEventListener("scroll", queue, { passive: true });
  addEventListener("resize", queue);
  document.addEventListener("visibilitychange", queue);
  update();
})();
