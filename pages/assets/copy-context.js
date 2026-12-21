(function () {
  function setStatus(button, message) {
    var panel = button.closest(".copy-panel");
    var status = panel ? panel.querySelector(".copy-status") : null;
    if (status) {
      status.textContent = message;
    }
  }

  async function copyFromButton(button) {
    var url = button.getAttribute("data-context-url");
    if (!url) {
      setStatus(button, "Copy failed: missing context URL.");
      return;
    }
    try {
      var response = await fetch(url, { cache: "no-store" });
      if (!response.ok) {
        throw new Error("HTTP " + response.status);
      }
      var text = await response.text();
      if (!text.trim()) {
        throw new Error("empty context");
      }
      window.focus();
      try {
        await navigator.clipboard.writeText(text);
      } catch (clipboardError) {
        var area = document.createElement("textarea");
        area.value = text;
        area.setAttribute("readonly", "");
        area.style.position = "fixed";
        area.style.left = "-9999px";
        document.body.appendChild(area);
        area.select();
        var copied = document.execCommand("copy");
        document.body.removeChild(area);
        if (!copied) {
          throw clipboardError;
        }
      }
      setStatus(button, "Copied Copilot learning context to the clipboard.");
    } catch (err) {
      var panel = button.closest(".copy-panel");
      var fallback = panel ? panel.querySelector(".copy-fallback") : null;
      if (!fallback && panel) {
        fallback = document.createElement("textarea");
        fallback.className = "copy-fallback";
        fallback.setAttribute("readonly", "");
        fallback.setAttribute("aria-label", "Copilot learning context");
        panel.appendChild(fallback);
      }
      try {
        var response = await fetch(button.getAttribute("data-context-url"), {
          cache: "no-store",
        });
        var text = await response.text();
        if (fallback) {
          fallback.value = text;
          fallback.focus();
          fallback.select();
        }
        setStatus(
          button,
          "Clipboard copy was blocked. The context is selected below; press Ctrl+C."
        );
      } catch (fallbackError) {
        setStatus(
          button,
          "Copy failed. Open the Markdown link and copy the file contents instead."
        );
      }
    }
  }

  document.addEventListener("click", function (event) {
    var target = event.target;
    if (!(target instanceof HTMLElement)) {
      return;
    }
    var button = target.closest(".copy-context");
    if (button instanceof HTMLButtonElement) {
      copyFromButton(button);
    }
  });
})();
