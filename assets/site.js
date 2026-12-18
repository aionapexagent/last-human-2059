/* LAST HUMAN · 2059 — countdown, dust, reveal */
(function () {
  var END = Date.UTC(2059, 11, 31, 23, 59, 59); // 31 December 2059, 23:59:59 UTC
  var els = {
    y: document.getElementById('c-y'),
    d: document.getElementById('c-d'),
    h: document.getElementById('c-h'),
    m: document.getElementById('c-m'),
    s: document.getElementById('c-s')
  };
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function tick() {
    var left = END - Date.now();
    if (left < 0) left = 0;
    var sec = Math.floor(left / 1000);
    var y = Math.floor(sec / 31557600); sec -= y * 31557600; // 365.25 d
    var d = Math.floor(sec / 86400); sec -= d * 86400;
    var h = Math.floor(sec / 3600); sec -= h * 3600;
    var m = Math.floor(sec / 60); sec -= m * 60;
    if (els.y) els.y.textContent = y;
    if (els.d) els.d.textContent = pad(d);
    if (els.h) els.h.textContent = pad(h);
    if (els.m) els.m.textContent = pad(m);
    if (els.s) els.s.textContent = pad(sec);
  }
  tick();
  setInterval(tick, 1000);

  // dust field: sparse drifting points, no interaction
  var cv = document.getElementById('dust');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (cv && !reduce) {
    var ctx = cv.getContext('2d');
    var W, H, pts = [];
    function size() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = cv.width = window.innerWidth * dpr;
      H = cv.height = window.innerHeight * dpr;
      cv.style.width = window.innerWidth + 'px';
      cv.style.height = window.innerHeight + 'px';
      var n = Math.round((window.innerWidth * window.innerHeight) / 26000);
      pts = [];
      for (var i = 0; i < n; i++) {
        pts.push({
          x: Math.random() * W, y: Math.random() * H,
          r: (0.4 + Math.random() * 1.1) * dpr,
          vx: (Math.random() - 0.5) * 0.05 * dpr,
          vy: (Math.random() - 0.5) * 0.05 * dpr,
          a: 0.08 + Math.random() * 0.42,
          e: Math.random() < 0.06
        });
      }
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i];
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0) p.x += W; if (p.x > W) p.x -= W;
        if (p.y < 0) p.y += H; if (p.y > H) p.y -= H;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, 6.2832);
        ctx.fillStyle = p.e ? 'rgba(207,90,46,' + p.a + ')' : 'rgba(236,229,215,' + p.a + ')';
        ctx.fill();
      }
      requestAnimationFrame(draw);
    }
    size(); draw();
    var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(size, 180); });
  }

  // scroll reveal
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); });
  }
})();
