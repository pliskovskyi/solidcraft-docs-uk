(function () {
  if (document.getElementById("solidcraft-uk-notice")) return;
  var banner = document.createElement("div");
  banner.id = "solidcraft-uk-notice";
  banner.style.cssText = [
    "background: #f0f6ff",
    "border-left: 4px solid #2563eb",
    "color: #1e293b",
    "padding: 10px 14px",
    "margin: 0 0 18px 0",
    "font-size: 0.92em",
    "line-height: 1.45",
    "border-radius: 4px"
  ].join(";");
  banner.innerHTML =
    'Цей посібник є українським перекладом офіційної англомовної документації SolidCraft. ' +
    'Оригінал англійською: <a href="https://docs.solidcraft.io/" target="_blank" rel="noopener">https://docs.solidcraft.io/</a>.<br>' +
    'Переклад виконано виробником філаменту для 3D-принтерів <a href="https://techfil.com.ua/" target="_blank" rel="noopener"><strong>Techfil</strong></a> (дата перекладу: 28.12.2026).';

  var main = document.querySelector("#content main") || document.querySelector("main");
  if (main) {
    main.insertBefore(banner, main.firstChild);
  }
})();
