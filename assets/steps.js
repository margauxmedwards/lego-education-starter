// The "try it" activities on the home page. Each one is a small pretend version of a real program.
(() => {
  const $ = (root, sel) => root.querySelector(sel);
  const say = (box, text, win) => { const p = $(box, '.result'); p.textContent = (win ? '✓ ' : '') + text; p.classList.toggle('win', !!win); };
  const code = (box, text) => { $(box, 'pre code').textContent = text; };
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Move from 0 to 1 over some milliseconds. A newer call with the same key cancels the older one.
  const running = {};
  function animate(key, ms, frame, done) {
    const id = running[key] = (running[key] || 0) + 1;
    let start;
    function tick(now) {
      if (running[key] !== id) return;
      start ??= now;
      const t = still ? 1 : Math.min(1, (now - start) / ms);
      frame(t);
      if (t < 1) requestAnimationFrame(tick); else if (done) done();
    }
    requestAnimationFrame(tick);
  }

  // 1. Connection Card
  const claim = document.getElementById('claim');
  const colour = $(claim, '#colour'), number = $(claim, '#number'), devices = claim.querySelectorAll('.devices button');
  const HEX = { ORANGE: '#ff9a3d', GREEN: '#6fd36f', BLUE: '#79a8ff', RED: '#ff7b7b', YELLOW: '#ffe04a', AZURE: '#7fe0f0', PURPLE: '#c79bff', MAGENTA: '#ff8ad8' };
  function card() {
    number.value = number.value.replace(/\D/g, '');
    claim.style.setProperty('--card', HEX[colour.value]);
    code(claim, `import legoeducation as le\n\nmotor = le.SingleMotor()\nmotor.connect(card_color=le.LEGO_COLOR_${colour.value},\n              card_serial="${number.value}")\nprint(motor.connected)\nmotor.disconnect()`);
  }
  function tapped() {
    const n = [...devices].filter(d => d.ariaPressed === 'true').length;
    say(claim, n === 3 ? 'All three light up in your colour. Your kit is claimed.' : `${n} of 3 devices tapped.`, n === 3);
  }
  devices.forEach(d => { d.ariaPressed = 'false'; d.onclick = () => { d.ariaPressed = 'true'; tapped(); }; });
  colour.onchange = () => { devices.forEach(d => d.ariaPressed = 'false'); card(); tapped(); };
  number.oninput = card;
  card();

  // 2. Turn a motor
  const move = document.getElementById('move');
  const degrees = $(move, '#degrees'), speed = $(move, '#speed'), spin = $(move, '#spin');
  function moveCode() {
    code(move, `import legoeducation as le\nimport kit\n\nmotor = kit.connect(le.SingleMotor)\nmotor.motor_run_for_degrees(${degrees.value}, speed=${speed.value})\nmotor.disconnect()`);
  }
  degrees.oninput = speed.oninput = () => { moveCode(); say(move, ''); };
  $(move, '.run').onclick = () => {
    const d = +degrees.value;
    animate('move', d * 100 / speed.value * 2, t => {
      spin.setAttribute('transform', `rotate(${d * t})`);
      $(move, '#turned').textContent = Math.round(d * t) + '°';
    }, () => say(move, d === 720 ? 'Two whole turns: 2 × 360 = 720.' : `That was ${d / 360} turns. One whole turn is 360 degrees.`, d === 720));
  };
  moveCode();

  // 3. Drive a square
  const square = document.getElementById('square');
  const path = $(square, 'polyline'), me = $(square, '.me'), SIDE = 24;
  let moves = [];
  const LINE = {
    F: 'robot.movement_move_for_degrees(360)',
    L: 'robot.movement_turn_for_degrees(90,\n    direction=le.MOVEMENT_TURN_DIRECTION_LEFT)',
    R: 'robot.movement_turn_for_degrees(90,\n    direction=le.MOVEMENT_TURN_DIRECTION_RIGHT)',
  };
  // Squares that end at the start: four sides and the same turn between them.
  const isSquare = s => /^(FRFRFRFR?|FLFLFLFL?)$/.test(s);
  function squareCode() {
    const s = moves.join('');
    let body;
    if (isSquare(s)) body = 'for side in range(4):\n' + [moves[0], moves[1]].map(m => '    ' + LINE[m].replace('\n', '\n    ')).join('\n');
    else body = moves.map(m => LINE[m]).join('\n') || '# press the buttons to add lines';
    code(square, `import legoeducation as le\nimport kit\n\nrobot = kit.connect(le.DoubleMotor)\n${body}\nrobot.disconnect()`);
  }
  function place(x, y, a) { me.setAttribute('transform', `translate(${x} ${y}) rotate(${a})`); }
  function reset() { running.square = (running.square || 0) + 1; path.setAttribute('points', '50,50'); place(50, 50, -90); say(square, ''); }
  square.querySelectorAll('[data-add]').forEach(b => b.onclick = () => {
    const what = b.dataset.add;
    if (what === 'clear') moves = [];
    else if (what === 'undo') moves.pop();
    else if (moves.length < 12) moves.push(what);
    reset(); squareCode();
  });
  $(square, '.run').onclick = () => {
    reset();
    let x = 50, y = 50, a = -90, i = 0;
    const points = ['50,50'];
    (function next() {
      const m = moves[i++];
      if (!m) {
        const s = moves.join('');
        say(square, isSquare(s) ? 'A square! Four sides, turning the same way each time.'
          : s ? 'Not a square yet. Think: how many sides, and what happens at each corner?' : 'Add some lines first.', isSquare(s));
        return;
      }
      const x0 = x, y0 = y, a0 = a;
      if (m === 'F') { x = Math.max(6, Math.min(94, x + SIDE * Math.cos(a * Math.PI / 180))); y = Math.max(6, Math.min(94, y + SIDE * Math.sin(a * Math.PI / 180))); }
      else a += m === 'R' ? 90 : -90;
      animate('square', 350, t => {
        const px = x0 + (x - x0) * t, py = y0 + (y - y0) * t;
        place(px, py, a0 + (a - a0) * t);
        path.setAttribute('points', [...points, `${px},${py}`].join(' '));
      }, () => { points.push(`${x},${y}`); next(); });
    })();
  };
  reset(); squareCode();

  // 4. Find the frog by colour (same idea, and the same number ranges, as follow.py)
  const vision = document.getElementById('vision');
  const [shot, mask] = vision.querySelectorAll('canvas');
  const W = shot.width, H = shot.height, FROG = [0.21, 0.31, 0.80, 0.79]; // where the frog is in the photo
  const sliders = ['h1', 'h2', 's1', 'v1'].map(id => $(vision, '#' + id));
  const photo = new Image();
  let pixels, hsv;
  function toHsv(data) {
    const out = new Uint8Array(W * H * 3);
    for (let i = 0; i < W * H; i++) {
      const r = data[4 * i], g = data[4 * i + 1], b = data[4 * i + 2], v = Math.max(r, g, b), d = v - Math.min(r, g, b);
      let h = !d ? 0 : v === r ? 60 * (g - b) / d : v === g ? 120 + 60 * (b - r) / d : 240 + 60 * (r - g) / d;
      if (h < 0) h += 360;
      out.set([h / 2, v ? d / v * 255 : 0, v], 3 * i); // OpenCV style: hue 0 to 179
    }
    return out;
  }
  function biggestPatch(on) {
    const seen = new Uint8Array(W * H);
    let best = null;
    for (let start = 0; start < W * H; start++) {
      if (!on[start] || seen[start]) continue;
      const todo = [start];
      let n = 0, x0 = W, y0 = H, x1 = 0, y1 = 0;
      seen[start] = 1;
      while (todo.length) {
        const p = todo.pop(), x = p % W, y = (p / W) | 0;
        n++; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
        for (const q of [x > 0 && p - 1, x < W - 1 && p + 1, y > 0 && p - W, y < H - 1 && p + W]) {
          if (q !== false && on[q] && !seen[q]) { seen[q] = 1; todo.push(q); }
        }
      }
      if (n > 60 && (!best || n > best.n)) best = { n, x0, y0, x1, y1 };
    }
    return best;
  }
  function look() {
    const [h1, h2, s1, v1] = sliders.map(s => +s.value);
    code(vision, `lower = (${h1}, ${s1}, ${v1})\nupper = (${h2}, 255, 255)\nmatches = cv2.inRange(hsv, lower, upper)`);
    if (!hsv) return;
    const on = new Uint8Array(W * H), out = new ImageData(W, H);
    for (let i = 0; i < W * H; i++) {
      const h = hsv[3 * i], s = hsv[3 * i + 1], v = hsv[3 * i + 2];
      on[i] = h >= h1 && h <= h2 && s >= s1 && v >= v1;
      out.data.set(on[i] ? [255, 255, 255, 255] : [0, 0, 0, 255], 4 * i);
    }
    mask.getContext('2d').putImageData(out, 0, 0);
    const ctx = shot.getContext('2d');
    ctx.putImageData(pixels, 0, 0);
    const box = biggestPatch(on);
    let score = 0;
    if (box) {
      ctx.strokeStyle = '#ff2d3a'; ctx.lineWidth = 3;
      ctx.strokeRect(box.x0, box.y0, box.x1 - box.x0, box.y1 - box.y0);
      const a = [box.x0 / W, box.y0 / H, box.x1 / W, box.y1 / H];
      const area = r => Math.max(0, r[2] - r[0]) * Math.max(0, r[3] - r[1]);
      const both = area([Math.max(a[0], FROG[0]), Math.max(a[1], FROG[1]), Math.min(a[2], FROG[2]), Math.min(a[3], FROG[3])]);
      score = both / (area(a) + area(FROG) - both);
    }
    say(vision, !box ? 'Nothing found. Which hue is green? Try between 20 and 90.'
      : score > 0.8 ? 'You found the frog. Those numbers are your robot\'s idea of "frog".'
      : 'Something found, but the box does not fit the frog yet.', score > 0.8);
  }
  photo.onload = () => {
    const ctx = shot.getContext('2d', { willReadFrequently: true });
    ctx.drawImage(photo, 0, 0, W, H);
    pixels = ctx.getImageData(0, 0, W, H);
    hsv = toHsv(pixels.data);
    look();
  };
  photo.src = 'img/frog.jpg';
  sliders.forEach(s => s.oninput = look);
  look();

  // 5. Write the steering rule
  const chase = document.getElementById('chase');
  const bot = $(chase, '.me'), toy = $(chase, 'image'), trail = $(chase, 'polyline');
  const won = new Set();
  const rule = name => [0, 1].map(i => +$(chase, `#${name}${i}`).value);
  function set(robot, frog) {
    bot.setAttribute('transform', `translate(${robot.x} ${robot.y}) rotate(${robot.a * 180 / Math.PI})`);
    toy.setAttribute('x', frog.x - 4.5); toy.setAttribute('y', frog.y - 5);
  }
  function drive(side) {
    // Work out the whole run first, then play it back.
    const frog = { x: 80, y: side === 'left' ? 14 : 56 }, robot = { x: 15, y: 35, a: 0 };
    const frames = [{ ...robot }];
    let why = 'time';
    for (let i = 0; i < 240; i++) {
      const dx = frog.x - robot.x, dy = frog.y - robot.y;
      const ahead = dx * Math.cos(robot.a) + dy * Math.sin(robot.a), across = dy * Math.cos(robot.a) - dx * Math.sin(robot.a);
      if (Math.hypot(dx, dy) < 15) { why = 'there'; break; }
      const frogX = across / ahead / Math.tan(35 * Math.PI / 180); // -1 left edge, 1 right edge
      if (ahead <= 0 || Math.abs(frogX) > 1) { why = 'lost'; break; }
      const [l, r] = rule(frogX < -0.15 ? 'left' : frogX > 0.15 ? 'right' : 'ahead');
      if (!l && !r) { why = 'stuck'; break; }
      robot.a += (l - r) * 0.0025;
      robot.x = Math.max(5, Math.min(95, robot.x + (l + r) * 0.012 * Math.cos(robot.a)));
      robot.y = Math.max(5, Math.min(65, robot.y + (l + r) * 0.012 * Math.sin(robot.a)));
      frames.push({ ...robot });
    }
    say(chase, '');
    animate('chase', frames.length * 20, t => {
      const n = Math.round(t * (frames.length - 1));
      set(frames[n], frog);
      trail.setAttribute('points', frames.slice(0, n + 1).map(f => `${f.x},${f.y}`).join(' '));
    }, () => {
      if (why === 'there') won.add(side); else won.delete(side);
      const text = {
        there: won.size === 2 ? 'Both sides work. You have written a steering program.' : 'Got it. Now test the other side.',
        lost: 'The frog slipped out of view. Which wheel must be faster to turn towards it?',
        stuck: 'The robot stopped short: one of your branches sets both wheels to 0.',
        time: 'Still not there. Try different speeds.',
      }[why];
      say(chase, text, why === 'there' && won.size === 2);
    });
  }
  chase.querySelectorAll('.run').forEach(b => b.onclick = () => drive(b.dataset.side));
  chase.querySelectorAll('select').forEach(s => s.onchange = () => { won.clear(); say(chase, ''); });
  set({ x: 15, y: 35, a: 0 }, { x: 80, y: 14 });
})();
