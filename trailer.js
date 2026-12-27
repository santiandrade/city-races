// The YouTube player loads only when the visitor asks for it: until then the page sets no cookies.
const trailer = document.querySelector(".trailer");
trailer.addEventListener("click", (event) => {
  if (event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  const player = document.createElement("iframe");
  player.src = `https://www.youtube-nocookie.com/embed/${trailer.dataset.video}?autoplay=1&rel=0`;
  player.title = trailer.dataset.title;
  player.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
  player.allowFullscreen = true;
  const frame = document.createElement("div");
  frame.className = "trailer";
  frame.append(player);
  trailer.replaceWith(frame);
  player.focus();
});
