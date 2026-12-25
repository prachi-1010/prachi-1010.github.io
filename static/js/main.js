(function () {
  'use strict';

  var prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initFlickeringGrids() {
    var canvases = document.querySelectorAll('.flicker-grid');
    if (!canvases.length) return;

    canvases.forEach(function (canvas) {
      var ctx = canvas.getContext('2d');
      if (!ctx) return;

      var squareSize = 3;
      var gridGap = 4;
      var step = squareSize + gridGap;
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var cols = 0;
      var rows = 0;
      var squares = null;

      function setup() {
        var parent = canvas.parentElement;
        var w = parent ? parent.clientWidth : window.innerWidth;
        var h = parent ? parent.clientHeight : 100;
        canvas.width = Math.max(1, Math.floor(w * dpr));
        canvas.height = Math.max(1, Math.floor(h * dpr));
        canvas.style.width = w + 'px';
        canvas.style.height = h + 'px';

        cols = Math.ceil(w / step);
        rows = Math.ceil(h / step);
        squares = new Float32Array(cols * rows);
        for (var i = 0; i < squares.length; i++) {
          squares[i] = 0.05 + Math.random() * 0.36;
        }
        draw();
      }

      function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        for (var c = 0; c < cols; c++) {
          for (var r = 0; r < rows; r++) {
            var op = squares[c * rows + r];
            if (op > 0.02) {
              ctx.fillStyle = ((c + r) % 3 === 0 ? 'rgba(29, 78, 216, ' : 'rgba(37, 99, 235, ') + op.toFixed(3) + ')';
              ctx.fillRect(c * step * dpr, r * step * dpr, squareSize * dpr, squareSize * dpr);
            }
          }
        }
      }

      setup();
      window.addEventListener('resize', setup, { passive: true });

      if (prefersReducedMotion) return;

      var last = 0;
      function tick(ts) {
        if (ts - last > 85) {
          last = ts;
          for (var i = 0; i < squares.length; i++) {
            if (Math.random() < 0.10) {
              squares[i] = 0.05 + Math.random() * 0.36;
            }
          }
          draw();
        }
        requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }

  function initBlurFade() {
    var items = document.querySelectorAll('.blur-fade');
    if (!items.length) return;

    if (prefersReducedMotion || !('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('visible'); });
      return;
    }

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.04, rootMargin: '0px 0px 40px 0px' }
    );

    items.forEach(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight) {
        el.classList.add('visible');
      } else {
        observer.observe(el);
      }
    });
  }

  function initContactForms() {
    document.querySelectorAll('.contact-form').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var feedback = form.querySelector('.form-feedback');
        var btn = form.querySelector('button[type="submit"]');
        var payload = {
          name: (form.querySelector('input[name="name"]') || {}).value || '',
          email: (form.querySelector('input[name="email"]') || {}).value || '',
          message: (form.querySelector('textarea[name="message"]') || {}).value || ''
        };

        if (feedback) {
          feedback.className = 'form-feedback';
          feedback.textContent = '';
        }
        if (btn) btn.disabled = true;

        fetch(form.getAttribute('action') || '/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        })
          .then(function (res) {
            var ct = res.headers.get('content-type') || '';
            if (!ct.includes('application/json')) {
              throw new Error('static-host');
            }
            return res.json().then(function (data) { return { ok: res.ok, data: data }; });
          })
          .then(function (result) {
            if (result.ok && result.data.ok) {
              if (feedback) {
                feedback.className = 'form-feedback success';
                feedback.textContent = result.data.message;
              }
              form.reset();
            } else if (feedback) {
              feedback.className = 'form-feedback error';
              feedback.textContent = (result.data && result.data.error) || 'Please check your input.';
            }
          })
          .catch(function () {
            if (!payload.email || payload.email.indexOf('@') === -1 || !payload.message.trim()) {
              if (feedback) {
                feedback.className = 'form-feedback error';
                feedback.textContent = 'Please enter a valid email address and message.';
              }
              return;
            }
            var subject = encodeURIComponent('Portfolio Note from ' + (payload.name.trim() || payload.email.trim()));
            var body = encodeURIComponent('From: ' + (payload.name.trim() || 'Visitor') + ' (' + payload.email.trim() + ')\n\n' + payload.message.trim());
            window.location.href = 'mailto:tatariaprachi10@gmail.com?subject=' + subject + '&body=' + body;
            if (feedback) {
              feedback.className = 'form-feedback success';
              feedback.textContent = 'Opening your email app to send directly to tatariaprachi10@gmail.com.';
            }
            form.reset();
          })
          .finally(function () {
            if (btn) btn.disabled = false;
          });
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initFlickeringGrids();
    initBlurFade();
    initContactForms();
  });
})();
