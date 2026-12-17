document.addEventListener("DOMContentLoaded", () => {
  // Auto-grow the post composer while typing.
  document.querySelectorAll("textarea").forEach((area) => {
    const resize = () => { area.style.height = "auto"; area.style.height = `${area.scrollHeight}px`; };
    area.addEventListener("input", resize);
  });
  // Prevent accidental double submission on forms.
  document.querySelectorAll("form").forEach((form) => {
    form.addEventListener("submit", () => {
      const button = form.querySelector('button[type="submit"], button:not([type])');
      if (button && !button.disabled) {
        button.dataset.originalText = button.textContent;
        button.disabled = true;
        window.setTimeout(() => { button.disabled = false; }, 1800);
      }
    });
  });
});
