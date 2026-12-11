document.querySelectorAll("pre[data-copy]").forEach((block) => {
  const code = block.querySelector("code");
  const button = document.createElement("button");
  const status = document.createElement("span");

  button.type = "button";
  button.className = "btn btn-secondary copy-code";
  button.textContent = block.dataset.copy;
  status.className = "copy-status";
  status.setAttribute("role", "status");

  button.addEventListener("click", async () => {
    status.textContent = "";
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = block.dataset.copied;
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = block.dataset.copyFailed;
    }
  });

  block.after(button, status);
});
