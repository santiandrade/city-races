// The YouTube player loads only when the visitor asks for it: until then the page sets no cookies.
(() => {
  const link = document.getElementById("trailer");
  const dialog = document.querySelector(".player");
  if (!dialog.showModal) return;
  link.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const player = document.createElement("iframe");
    player.src = `https://www.youtube-nocookie.com/embed/${link.dataset.video}?autoplay=1&rel=0`;
    player.title = dialog.getAttribute("aria-label");
    player.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
    player.allowFullscreen = true;
    dialog.append(player);
    dialog.showModal();
  });
  dialog.addEventListener("click", event => { if (event.target === dialog || event.target.closest("button")) dialog.close(); });
  dialog.addEventListener("close", () => dialog.querySelector("iframe")?.remove());
})();
