document.querySelectorAll("button.copy").forEach(function (button) {
  var label = button.textContent;
  button.addEventListener("click", function () {
    var code = document.querySelector("pre.code code").textContent;
    navigator.clipboard.writeText(code).then(function () {
      button.textContent = button.dataset.copied;
      setTimeout(function () { button.textContent = label; }, 2000);
    });
  });
});
