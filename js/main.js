// 幼學瓊林：網站腳本

// 每聯正文下加「註」「典」開關，註文與典故默認收起
document.querySelectorAll('section.lian').forEach(function (lian) {
  var zhengwen = lian.querySelector('.zhengwen');
  var bar = document.createElement('div');
  bar.className = 'toggles';

  [['註', 'zhujie'], ['典', 'diangu']].forEach(function (kind) {
    var notes = lian.querySelectorAll('.' + kind[1]);
    if (!notes.length) return;

    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'toggle toggle-' + kind[1];
    button.textContent = kind[0];

    function show(open) {
      button.setAttribute('aria-expanded', open);
      notes.forEach(function (note) { note.hidden = !open; });
    }
    button.addEventListener('click', function () {
      show(button.getAttribute('aria-expanded') !== 'true');
    });
    show(false);
    bar.appendChild(button);
  });

  if (zhengwen && bar.children.length) zhengwen.after(bar);
});
