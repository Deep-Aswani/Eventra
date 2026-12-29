"use strict";

document.querySelectorAll("[data-image-preview-input]").forEach((input) => {
  const preview = document.querySelector("[data-image-preview]");
  if (!preview) return;

  let previewUrl;
  input.addEventListener("change", () => {
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    const [file] = input.files;
    if (!file) {
      preview.hidden = true;
      preview.removeAttribute("src");
      return;
    }
    previewUrl = URL.createObjectURL(file);
    preview.src = previewUrl;
    preview.hidden = false;
  });
});
