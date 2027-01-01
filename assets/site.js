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
  const view = sim.querySelector('.view'), frog = sim.querySelector('.frog');
  const pos = sim.querySelector('#pos'), size = sim.querySelector('#size');

  function update() {
    const width = size.value / 100;
    const centre = width / 2 + (pos.value / 100) * (1 - width);
    frog.style.width = width * 100 + '%';
    frog.style.left = (centre - width / 2) * 100 + '%';
    const error = (centre - 0.5) * 2;
    const turn = Math.abs(error) > DEAD_ZONE ? Math.trunc(error * TURN) : 0;
    const close = width >= STOP_WIDTH;
    const speeds = close ? [0, 0] : [FORWARD + turn, FORWARD - turn];
    ['l', 'r'].forEach((side, i) => {
      sim.querySelector(`#${side}bar`).style.width = speeds[i] / (FORWARD + TURN) * 100 + '%';
      sim.querySelector(`#${side}val`).textContent = speeds[i];
    });
    sim.querySelector('#says').textContent = close ? 'Close enough. The robot stops.'
      : turn < 0 ? 'Frog is to the left, so the right wheel goes faster.'
      : turn > 0 ? 'Frog is to the right, so the left wheel goes faster.'
      : 'Frog is ahead. Drive straight.';
  }

  function drag(event) {
    const box = view.getBoundingClientRect(), width = size.value / 100;
    const x = (event.clientX - box.left) / box.width;
    pos.value = Math.max(0, Math.min(1, (x - width / 2) / (1 - width))) * 100;
    update();
  }
  view.addEventListener('pointerdown', e => { view.setPointerCapture(e.pointerId); drag(e); });
  view.addEventListener('pointermove', e => { if (view.hasPointerCapture(e.pointerId)) drag(e); });
  pos.oninput = size.oninput = update;
  sim.querySelector('#mask').onchange = e => view.classList.toggle('masked', e.target.checked);
  update();
}
