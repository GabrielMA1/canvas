// Finished studio/concept samples. Posters load immediately; the MP4 files
// download only when visitors choose to play them. All samples are silent.
(() => {
  "use strict";
  const videos = [];
  document.querySelectorAll("[data-video-slot]").forEach((slot) => {
    const video = slot.querySelector("video");
    const source = video?.querySelector("source");
    const status = slot.querySelector("[data-video-status]");
    if (!video || !source) return;

    videos.push(video);
    slot.classList.add("is-ready");
    video.preload = "none";
    if (slot.dataset.poster) video.poster = slot.dataset.poster;
    if (status) status.textContent = "12-second sample · designed for sound-off viewing";
    video.addEventListener("play", () => {
      videos.forEach((other) => { if (other !== video) other.pause(); });
    });
    const showError = () => {
      if (!status) return;
      status.textContent = "Playback unavailable. ";
      const link = document.createElement("a");
      link.href = source.src;
      link.textContent = "Open the sample video";
      status.append(link);
    };
    video.addEventListener("error", showError);
    source.addEventListener("error", showError);
  });
})();
