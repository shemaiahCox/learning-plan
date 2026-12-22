(function () {
  var CONTINUE_PREFIX = "Continue\n\n";
  var RESET_MS = 2500;

  function panelFor(button) {
    return button.closest(".copy-panel");
  }

  function setStatus(button, message) {
    var panel = panelFor(button);
    var status = panel ? panel.querySelector(".copy-status") : null;
    if (status) {
      status.textContent = message;
    }
  }

  function setCopiedState(button, copied) {
    button.classList.toggle("is-copied", copied);
    button.setAttribute("aria-pressed", copied ? "true" : "false");
    button.textContent = copied ? "Copied" : "Copy Copilot Context";
  }

  function pasteReadyText(markdown) {
    var body = String(markdown || "").replace(/^\uFEFF/, "");
    if (body.indexOf(CONTINUE_PREFIX) === 0) {
      return body;
    }
    return CONTINUE_PREFIX + body;
  }

  async function fetchContext(url) {
    var response = await fetch(url, { cache: "no-store" });
    if (!response.ok) {
      throw new Error("HTTP " + response.status);
    }
    var text = await response.text();
    if (!text.trim()) {
      throw new Error("empty context");
    }
    return pasteReadyText(text);
  }

  async function writeClipboard(text) {
    window.focus();
    try {
      await navigator.clipboard.writeText(text);
      return;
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
  }

  function showFallback(button, text) {
    var panel = panelFor(button);
    var fallback = panel ? panel.querySelector(".copy-fallback") : null;
    if (!fallback && panel) {
      fallback = document.createElement("textarea");
      fallback.className = "copy-fallback";
      fallback.setAttribute("readonly", "");
      fallback.setAttribute("aria-label", "Copilot session context");
      panel.appendChild(fallback);
    }
    if (fallback) {
      fallback.value = text;
      fallback.focus();
      fallback.select();
    }
  }

  async function copyFromButton(button) {
    var url = button.getAttribute("data-context-url");
    if (!url) {
      setCopiedState(button, false);
      setStatus(button, "Copy failed: missing context URL.");
      return;
    }
    button.disabled = true;
    try {
      var text = await fetchContext(url);
      try {
        await writeClipboard(text);
        setCopiedState(button, true);
        setStatus(button, "Copied. Paste into Copilot to continue.");
        window.setTimeout(function () {
          setCopiedState(button, false);
        }, RESET_MS);
      } catch (clipboardError) {
        setCopiedState(button, false);
        showFallback(button, text);
        setStatus(
          button,
          "Clipboard copy was blocked. The context is selected below; press Ctrl+C."
        );
      }
    } catch (err) {
      setCopiedState(button, false);
      setStatus(
        button,
        "Copy failed. Open the Markdown link and copy the file contents instead."
      );
    } finally {
      button.disabled = false;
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
