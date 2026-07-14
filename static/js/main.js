/* AWAD HOME — shared UI behaviour: 3D tilt cards, gallery, kiosk mode, nav. */
(function () {
  // ----- 3D tilt on cards (pointer-driven perspective) -----
  var MAX_TILT = 8; // degrees

  function attachTilt(el, depth) {
    el.style.transform = 'perspective(900px)';
    el.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return; // no tilt-follow on touch
      var r = el.getBoundingClientRect();
      var px = (e.clientX - r.left) / r.width - 0.5;
      var py = (e.clientY - r.top) / r.height - 0.5;
      el.style.transform =
        'perspective(900px) rotateY(' + (px * depth) + 'deg)' +
        ' rotateX(' + (-py * depth) + 'deg) translateZ(6px)';
    });
    el.addEventListener('pointerleave', function () {
      el.style.transform = 'perspective(900px)';
      el.style.transition = 'transform .45s ease';
      setTimeout(function () { el.style.transition = ''; }, 450);
    });
  }

  document.querySelectorAll('.tilt').forEach(function (el) {
    attachTilt(el, MAX_TILT);
  });
  document.querySelectorAll('.tilt-deep').forEach(function (el) {
    attachTilt(el, MAX_TILT * 1.6);
  });

  // ----- Product gallery thumbnails -----
  var mainImg = document.getElementById('galleryMain');
  if (mainImg) {
    document.querySelectorAll('.gallery-thumbs .thumb').forEach(function (btn) {
      btn.addEventListener('click', function () {
        mainImg.src = btn.dataset.src;
        document.querySelectorAll('.gallery-thumbs .thumb')
          .forEach(function (b) { b.classList.remove('active'); });
        btn.classList.add('active');
      });
    });
  }

  // ----- Kiosk / showroom full-screen mode (for the store's Samsung tab) -----
  var kioskBtn = document.getElementById('kioskBtn');
  if (kioskBtn) {
    kioskBtn.addEventListener('click', function () {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch(function () {});
      } else {
        document.exitFullscreen();
      }
    });
    document.addEventListener('fullscreenchange', function () {
      document.body.classList.toggle('kiosk', !!document.fullscreenElement);
    });
  }

  // ----- Mobile nav toggle -----
  var navToggle = document.getElementById('navToggle');
  var nav = document.getElementById('mainNav');
  if (navToggle && nav) {
    navToggle.addEventListener('click', function () {
      nav.classList.toggle('open');
    });
  }
})();
