// Windows / Mac / Linux switch, on pages with parts marked data-os. Without it, every part shows.
(() => {
  const title = document.querySelector('.doc main h1');
  if (!title || !document.querySelector('main [data-os]')) return;
  const names = {windows: 'Windows', mac: 'Mac', linux: 'Linux'};
  const device = navigator.userAgent;
  let chosen = /Mac|iPhone|iPad/.test(device) ? 'mac' : /Linux|X11|CrOS/.test(device) && !/Android/.test(device) ? 'linux' : 'windows';
  try { const saved = localStorage.getItem('os'); if (Object.hasOwn(names, saved)) chosen = saved; } catch {}
  const bar = document.createElement('div');
  bar.className = 'os-switch';
  bar.setAttribute('role', 'group');
  bar.setAttribute('aria-label', 'Show steps for');
  bar.append('My laptop is:');
  const show = os => {
    document.documentElement.dataset.show = os;
    bar.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.value === os));
  };
  for (const [os, name] of Object.entries(names)) {
    const button = document.createElement('button');
    button.type = 'button';
    button.value = os;
    button.textContent = name;
    button.onclick = () => { show(os); try { localStorage.setItem('os', os); } catch {} };
    bar.append(button);
  }
  title.after(bar);
  show(chosen);
})();

// Copy buttons on code blocks.
document.querySelectorAll('main pre').forEach(pre => {
  if (!navigator.clipboard) return;
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'copy';
  button.textContent = 'Copy';
  button.onclick = async () => {
    try { await navigator.clipboard.writeText(pre.innerText.trimEnd()); button.textContent = 'Copied'; }
    catch { button.textContent = 'Select and copy'; }
    setTimeout(() => button.textContent = 'Copy', 1500);
  };
  const wrap = document.createElement('div');
  wrap.className = 'codewrap';
  pre.replaceWith(wrap);
  wrap.append(pre, button);
});

// Home page simulation. Keep these numbers the same as steer() in follow.py.
const sim = document.getElementById('sim');
if (sim) {
  const FORWARD = 25, TURN = 20, DEAD_ZONE = 0.15, STOP_WIDTH = 0.4;
  // Pretend-world sizes: these are for the drawing, not measured from the robot.
  const HALF_VIEW = Math.tan(35 * Math.PI / 180), FROG = 7, TRACK = 11, SCALE = 0.45, W = 100, H = 64;
  const floor = sim.querySelector('.floor'), bot = sim.querySelector('.bot'), toy = sim.querySelector('.toy');
  const trail = sim.querySelector('.trail'), view = sim.querySelector('.view'), seen = view.querySelector('.frog');
  let robot, frog, path, speeds, running = false, last = 0;

  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

  // Where the frog appears in the picture, as fractions of its width. null = not in view.
  function look() {
    const dx = frog.x - robot.x, dy = frog.y - robot.y;
    const ahead = dx * Math.cos(robot.a) + dy * Math.sin(robot.a) - 4;
    const side = dy * Math.cos(robot.a) - dx * Math.sin(robot.a);
    if (ahead < 1) return null;
    const centre = 0.5 + side / ahead / HALF_VIEW / 2, width = FROG / ahead / HALF_VIEW / 2;
    const x = Math.max(0, centre - width / 2), w = Math.min(1, centre + width / 2) - x;
    return w > 0.02 ? { x, w } : null;
  }

  function steer(box) {
    if (!box || box.w >= STOP_WIDTH) return [0, 0];
    const error = (box.x + box.w / 2 - 0.5) * 2;
    const turn = Math.abs(error) > DEAD_ZONE ? Math.trunc(error * TURN) : 0;
    return [FORWARD + turn, FORWARD - turn];
  }

  function draw(box) {
    bot.setAttribute('transform', `translate(${robot.x} ${robot.y}) rotate(${robot.a * 180 / Math.PI})`);
    toy.setAttribute('x', frog.x - 4.5);
    toy.setAttribute('y', frog.y - 5);
    trail.setAttribute('points', path.join(' '));
    seen.hidden = !box;
    if (box) { seen.style.left = box.x * 100 + '%'; seen.style.width = box.w * 100 + '%'; }
    ['l', 'r'].forEach((s, i) => {
      sim.querySelector(`#${s}bar`).style.width = speeds[i] / (FORWARD + TURN) * 100 + '%';
      sim.querySelector(`#${s}val`).textContent = speeds[i];
    });
    const [l, r] = speeds;
    sim.querySelector('#says').textContent = !box ? "Can't see the frog, so the robot waits. Drag it into view."
      : box.w >= STOP_WIDTH ? 'Close enough. The robot stops.'
      : l < r ? 'Frog is to the left, so the right wheel goes faster.'
      : l > r ? 'Frog is to the right, so the left wheel goes faster.'
      : 'Frog is ahead. Drive straight.';
  }

  function step(time) {
    const dt = Math.min(0.05, (time - last) / 1000 || 0);
    last = time;
    const box = look();
    speeds = steer(box);
    const [l, r] = speeds, v = (l + r) / 2 * SCALE;
    robot.a += (l - r) / TRACK * SCALE * dt;
    robot.x = clamp(robot.x + v * Math.cos(robot.a) * dt, 6, W - 6);
    robot.y = clamp(robot.y + v * Math.sin(robot.a) * dt, 6, H - 6);
    if (l || r) { path.push(`${robot.x.toFixed(1)},${robot.y.toFixed(1)}`); if (path.length > 240) path.shift(); }
    draw(box);
    running = Boolean(l || r);
    if (running) requestAnimationFrame(step);
  }

  function go() {
    if (!running) { running = true; last = 0; requestAnimationFrame(step); }
  }

  function reset(drive) {
    robot = { x: 16, y: 46, a: -0.25 };
    frog = { x: 78, y: 22 };
    path = [];
    speeds = steer(look());
    draw(look());
    if (drive) go();
  }

  function place(x, y) {
    frog = { x: clamp(x, 4, W - 4), y: clamp(y, 5, H - 4) };
    speeds = steer(look());
    draw(look());
    go();
  }

  function drag(event) {
    const point = new DOMPoint(event.clientX, event.clientY).matrixTransform(floor.getScreenCTM().inverse());
    place(point.x, point.y);
  }
  floor.addEventListener('pointerdown', e => { floor.setPointerCapture(e.pointerId); drag(e); });
  floor.addEventListener('pointermove', e => { if (floor.hasPointerCapture(e.pointerId)) drag(e); });
  floor.addEventListener('keydown', e => {
    const move = { ArrowLeft: [-4, 0], ArrowRight: [4, 0], ArrowUp: [0, -4], ArrowDown: [0, 4] }[e.key];
    if (move) { e.preventDefault(); place(frog.x + move[0], frog.y + move[1]); }
  });
  sim.querySelector('#reset').onclick = () => reset(true);
  sim.querySelector('#mask').onchange = e => view.classList.toggle('masked', e.target.checked);
  reset(!matchMedia('(prefers-reduced-motion: reduce)').matches);
}
