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
  const sections = [...document.querySelectorAll("main > section")];
  const up = document.querySelector(".arrow.up");
  const down = document.querySelector(".arrow.down");
  let paused = false, queued = false, resting;

  const ease = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };

  // The two arrows never move: each one takes to the scene before or after the one on screen.
  function point(arrow, section) {
    arrow.hidden = !section;
    if (!section) return;
    arrow.href = `#${section.id}`;
    arrow.setAttribute("aria-label", section.dataset.name);
  }

  function guide() {
    const near = innerHeight * 0.25;
    const top = section => section.getBoundingClientRect().top;
    const ended = scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    point(up, sections.filter(section => top(section) < -near).at(-1));
    point(down, ended ? null : sections.find(section => top(section) > near));
    down.classList.toggle("first", up.hidden);
  }

  // An arrow does not show over a text, where the page may stop on a phone.
  function rest() {
    const range = document.createRange();
    const boxes = [...document.querySelectorAll("main :is(h1, h2, p, li, .button)")].map(text => {
      range.selectNodeContents(text);  // The letters, not the whole width of their block.
      return range.getBoundingClientRect();
    });
    for (const arrow of [up, down]) {
      const { left, right, top, bottom } = arrow.firstElementChild.getBoundingClientRect();
      arrow.classList.toggle("covered", boxes.some(box => box.left < right && box.right > left && box.top < bottom && box.bottom > top));
    }
    document.documentElement.classList.remove("moving");
  }

  // They fade out while the page moves, so that no text goes by under them.
  function moving() {
    document.documentElement.classList.add("moving");
    clearTimeout(resting);
    resting = setTimeout(rest, 160);
    queue();
  }

  function update() {
    queued = false;
    guide();
    const height = innerHeight;
    const over = more.getBoundingClientRect().top <= 0;  // The last section hides every scene.
    // How far each scene has arrived: it is all there before its section reaches the top.
    const arrived = scenes.map(({ section }, i) => {
      if (!i) return 1;
      const top = section.getBoundingClientRect().top / height;
      return ease((0.8 - top) / 0.45);
    });
    let playing = false;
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
      playing ||= visible;
      if (visible && !paused) { if (media.paused) media.play().catch(() => {}); }
      else if (!media.paused) media.pause();
      // The next video starts loading one game ahead.
      if (media.preload === "none" && i && scenes[i - 1].section.getBoundingClientRect().top < height * 0.9) {
        media.preload = "auto";
        media.load();
      }
    });
    toggle.hidden = !playing;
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
  addEventListener("scroll", moving, { passive: true });
  addEventListener("resize", moving);
  document.addEventListener("visibilitychange", queue);
  update();
})();
