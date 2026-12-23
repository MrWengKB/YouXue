// 幼學瓊林：網站腳本

// 章節頁在 content/<卷>/ 下，資料路徑按本腳本的位置推算
var pinyinUrl = new URL('../data/pinyin.json', document.currentScript.src);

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

// 正文、增文與序文中的非一級字，於字下加漢語拼音（data/pinyin.json）；紅色小字注音不處理。
// 個別字在某處讀音不同時，在 HTML 中寫 <span data-py="讀音">字</span>。
function addPinyin(pinyin) {
  document.querySelectorAll('.zhengwen, .xu').forEach(function (p) {
    var walker = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
    var nodes = [];
    while (walker.nextNode()) {
      if (!walker.currentNode.parentElement.closest('.yin')) nodes.push(walker.currentNode);
    }
    nodes.forEach(function (node) {
      var own = node.parentElement.dataset.py;
      var chars = Array.from(node.data);
      if (!own && !chars.some(function (ch) { return pinyin[ch]; })) return;

      var fragment = document.createDocumentFragment();
      chars.forEach(function (ch) {
        var reading = own || pinyin[ch];
        if (!reading) return fragment.append(ch);
        var ruby = document.createElement('ruby');
        var rp = function (text) {
          var el = document.createElement('rp');
          el.textContent = text;
          return el;
        };
        var rt = document.createElement('rt');
        rt.textContent = reading;
        ruby.append(ch, rp('('), rt, rp(')'));
        fragment.append(ruby);
      });
      node.replaceWith(fragment);
    });
  });
}

if (document.querySelector('.zhengwen, .xu')) {
  fetch(pinyinUrl).then(function (res) {
    if (!res.ok) throw new Error(res.status);
    return res.json();
  }).then(addPinyin).catch(function (error) { console.error('拼音載入失敗', error); });
}
