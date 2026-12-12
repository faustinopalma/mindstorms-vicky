document.querySelectorAll("button.copy").forEach(function (button) {
  var label = button.textContent;
  button.addEventListener("click", function () {
    var box = button.closest(".code-block") || document;
    var code = box.querySelector("pre.code code").textContent;
    navigator.clipboard.writeText(code).then(function () {
      button.textContent = button.dataset.copied;
      setTimeout(function () { button.textContent = label; }, 2000);
    });
  });
});
