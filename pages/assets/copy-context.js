(function () {
  var CONTINUE_PREFIX = "Continue\n\n";
  var RESET_MS = 2500;

  function panelFor(button) {
    return button.closest(".copy-panel");
  }

  function copyMode(button) {
    return button.getAttribute("data-copy-mode") || "context";
  }

  function buttonLabel(button) {
    return button.getAttribute("data-copy-label") || button.textContent || "Copy";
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
    button.textContent = copied ? "Copied" : buttonLabel(button);
  }

  function pasteReadyContext(markdown) {
    var body = String(markdown || "").replace(/^\uFEFF/, "");
    if (body.indexOf(CONTINUE_PREFIX) === 0) {
      return body;
    }
    return CONTINUE_PREFIX + body;
  }

  function pasteReadyResume(text) {
    return String(text || "").replace(/^\uFEFF/, "").trim() + "\n";
  }

  async function fetchText(url) {
    var response = await fetch(url, { cache: "no-store" });
    if (!response.ok) {
      throw new Error("HTTP " + response.status);
    }
    var text = await response.text();
    if (!text.trim()) {
      throw new Error("empty copy source");
    }
    return text;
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
      fallback.setAttribute(
        "aria-label",
        copyMode(button) === "resume" ? "Resume prompt" : "Copilot session context"
      );
      panel.appendChild(fallback);
    }
    if (fallback) {
      fallback.value = text;
      fallback.focus();
      fallback.select();
    }
  }

  async function copyFromButton(button) {
    var mode = copyMode(button);
    var url =
      mode === "resume"
        ? button.getAttribute("data-resume-url")
        : button.getAttribute("data-context-url");
    if (!url) {
      setCopiedState(button, false);
      setStatus(
        button,
        mode === "resume"
          ? "Copy failed: missing resume prompt URL."
          : "Copy failed: missing context URL."
      );
      return;
    }
    button.disabled = true;
    try {
      var raw = await fetchText(url);
      var text = mode === "resume" ? pasteReadyResume(raw) : pasteReadyContext(raw);
      try {
        await writeClipboard(text);
        setCopiedState(button, true);
        setStatus(
          button,
          mode === "resume"
            ? "Copied. Paste into the existing Copilot conversation."
            : "Copied. Paste into a new Copilot conversation."
        );
        window.setTimeout(function () {
          setCopiedState(button, false);
        }, RESET_MS);
      } catch (clipboardError) {
        setCopiedState(button, false);
        showFallback(button, text);
        setStatus(
          button,
          "Clipboard copy was blocked. The text is selected below; press Ctrl+C."
        );
      }
    } catch (err) {
      setCopiedState(button, false);
      setStatus(
        button,
        mode === "resume"
          ? "Copy failed. Open the resume prompt link and copy the file contents instead."
          : "Copy failed. Open the Markdown link and copy the file contents instead."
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
