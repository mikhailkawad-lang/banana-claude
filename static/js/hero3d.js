/* AWAD HOME — Three.js hero scene.
   Floating Samsung-style product silhouettes (TV panel, fridge, washer drum,
   soundbar) drifting in a particle field, with pointer parallax. */
(function () {
  var canvas = document.getElementById('hero3d');
  if (!canvas || typeof THREE === 'undefined') return;

  var renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  var scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x04060f, 0.045);

  var camera = new THREE.PerspectiveCamera(55, 1, 0.1, 100);
  camera.position.set(0, 0, 14);

  // Lights
  scene.add(new THREE.AmbientLight(0x4455aa, 0.7));
  var key = new THREE.DirectionalLight(0x88aaff, 1.4);
  key.position.set(5, 8, 6);
  scene.add(key);
  var rim = new THREE.PointLight(0x22d3ee, 2.2, 40);
  rim.position.set(-8, -4, 4);
  scene.add(rim);
  var warm = new THREE.PointLight(0xe11d63, 1.2, 35);
  warm.position.set(9, 5, -4);
  scene.add(warm);

  var bodyMat = new THREE.MeshStandardMaterial({
    color: 0x10162e, metalness: 0.85, roughness: 0.25
  });
  var glassMat = new THREE.MeshStandardMaterial({
    color: 0x1428a0, metalness: 0.9, roughness: 0.12,
    emissive: 0x0a1a66, emissiveIntensity: 0.8
  });
  var edgeMat = new THREE.LineBasicMaterial({ color: 0x3b82f6, transparent: true, opacity: 0.55 });

  function withEdges(mesh) {
    var edges = new THREE.LineSegments(
      new THREE.EdgesGeometry(mesh.geometry), edgeMat);
    mesh.add(edges);
    return mesh;
  }

  var products = new THREE.Group();

  // TV — thin glowing panel
  var tv = new THREE.Group();
  tv.add(withEdges(new THREE.Mesh(new THREE.BoxGeometry(4.6, 2.7, 0.12), glassMat)));
  var stand = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.08, 0.9), bodyMat);
  stand.position.y = -1.6;
  tv.add(stand);
  tv.position.set(0, 0.4, 0);
  products.add(tv);

  // Fridge — tall two-door box
  var fridge = new THREE.Group();
  fridge.add(withEdges(new THREE.Mesh(new THREE.BoxGeometry(1.7, 3.4, 1.3), bodyMat)));
  var seam = new THREE.Mesh(new THREE.BoxGeometry(1.72, 0.03, 1.32), glassMat);
  seam.position.y = 0.5;
  fridge.add(seam);
  fridge.position.set(-6.2, -0.4, -2);
  products.add(fridge);

  // Washing machine — cube with glowing drum ring
  var washer = new THREE.Group();
  washer.add(withEdges(new THREE.Mesh(new THREE.BoxGeometry(1.9, 1.9, 1.9), bodyMat)));
  var drum = new THREE.Mesh(
    new THREE.TorusGeometry(0.62, 0.09, 16, 48), glassMat);
  drum.position.z = 0.96;
  washer.add(drum);
  washer.position.set(6.4, -1.2, -1.5);
  products.add(washer);

  // Soundbar — long slim bar
  var soundbar = withEdges(new THREE.Mesh(new THREE.BoxGeometry(4.2, 0.35, 0.5), bodyMat));
  soundbar.position.set(4.8, 2.8, -3);
  products.add(soundbar);

  // AC unit — wide rounded slab
  var ac = withEdges(new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.8, 0.7), bodyMat));
  ac.position.set(-5.2, 2.6, -3.5);
  products.add(ac);

  scene.add(products);

  // Particle field
  var COUNT = 700;
  var positions = new Float32Array(COUNT * 3);
  for (var i = 0; i < COUNT; i++) {
    positions[i * 3] = (Math.random() - 0.5) * 46;
    positions[i * 3 + 1] = (Math.random() - 0.5) * 26;
    positions[i * 3 + 2] = (Math.random() - 0.5) * 30 - 4;
  }
  var pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  var particles = new THREE.Points(pGeo, new THREE.PointsMaterial({
    color: 0x5b8cff, size: 0.05, transparent: true, opacity: 0.7
  }));
  scene.add(particles);

  // Pointer parallax (mouse or touch)
  var targetX = 0, targetY = 0;
  function onPointer(x, y) {
    targetX = (x / window.innerWidth - 0.5) * 2;
    targetY = (y / window.innerHeight - 0.5) * 2;
  }
  window.addEventListener('mousemove', function (e) { onPointer(e.clientX, e.clientY); });
  window.addEventListener('touchmove', function (e) {
    if (e.touches[0]) onPointer(e.touches[0].clientX, e.touches[0].clientY);
  }, { passive: true });

  function resize() {
    var w = canvas.clientWidth || canvas.parentElement.clientWidth;
    var h = canvas.clientHeight || canvas.parentElement.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  }
  window.addEventListener('resize', resize);
  resize();

  var clock = new THREE.Clock();

  function animate() {
    requestAnimationFrame(animate);
    var t = clock.getElapsedTime();

    tv.rotation.y = Math.sin(t * 0.35) * 0.35;
    tv.position.y = 0.4 + Math.sin(t * 0.8) * 0.15;

    fridge.rotation.y = t * 0.25;
    fridge.position.y = -0.4 + Math.sin(t * 0.6 + 1) * 0.2;

    washer.rotation.y = -t * 0.3;
    washer.children[1].rotation.z = t * 1.6; // spin the drum ring
    washer.position.y = -1.2 + Math.sin(t * 0.7 + 2) * 0.18;

    soundbar.rotation.z = Math.sin(t * 0.5) * 0.12;
    soundbar.position.y = 2.8 + Math.sin(t * 0.9 + 3) * 0.14;

    ac.rotation.y = Math.sin(t * 0.4 + 1) * 0.4;
    ac.position.y = 2.6 + Math.sin(t * 0.75 + 4) * 0.12;

    particles.rotation.y = t * 0.02;

    camera.position.x += (targetX * 1.6 - camera.position.x) * 0.04;
    camera.position.y += (-targetY * 1.0 - camera.position.y) * 0.04;
    camera.lookAt(0, 0, 0);

    renderer.render(scene, camera);
  }
  animate();
})();
