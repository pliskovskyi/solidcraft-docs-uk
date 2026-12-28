// Додає вгорі кожної сторінки помітну плашку про те, що це переклад, з посиланням на оригінальне англомовне керівництво.
(function () {
  function add() {
    var main = document.querySelector('main');
    if (!main || main.querySelector('.uk-translation-note')) return;
    var d = document.createElement('div');
    d.className = 'uk-translation-note';
    d.innerHTML = '<strong>Цей посібник є українським перекладом офіційної англомовної документації SolidCraft.</strong> Оригінал англійською: <a href="https://docs.solidcraft.io/">https://docs.solidcraft.io/</a>.';
    main.insertBefore(d, main.firstChild);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add();
})();
