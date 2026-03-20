/* ============================================================
   script.js  —  Form Validation & Interaction
   Symbiosis International University · Admission Form
   ============================================================ */

/* ── Utility Helpers ─────────────────────────────────────── */
const $ = (id) => document.getElementById(id);

function setOk(id) {
  $(id).classList.add('ok');
  $(id).classList.remove('err');
}

function setErr(id) {
  $(id).classList.add('err');
  $(id).classList.remove('ok');
}

function show(id) { $(id).classList.add('show'); }
function hide(id) { $(id).classList.remove('show'); }

/* ── Progress Bar ────────────────────────────────────────── */
const tracked = ['fullName', 'emailId', 'pwd', 'cpwd', 'course'];

function updateProgress() {
  let filled = tracked.filter((id) => $(id).value.trim()).length;
  if (document.querySelector('input[name="gender"]:checked')) filled++;

  const total = tracked.length + 1; // +1 for gender
  const pct   = Math.round((filled / total) * 100);

  $('progFill').style.width   = pct + '%';
  $('progLabel').textContent  = pct + '%';
}

tracked.forEach((id) => {
  $(id).addEventListener('input',  updateProgress);
  $(id).addEventListener('change', updateProgress);
});

/* ── Toggle Password Visibility ──────────────────────────── */
function togglePwd(fieldId, btn) {
  const field = $(fieldId);
  if (field.type === 'password') {
    field.type      = 'text';
    btn.textContent = '🙈';
  } else {
    field.type      = 'password';
    btn.textContent = '👁️';
  }
}

/* ── Validators ──────────────────────────────────────────── */

// 1. Full Name — letters & spaces only, min 3 chars
function vName() {
  const ok = /^[A-Za-z\s]{3,60}$/.test($('fullName').value.trim());
  if (ok) {
    setOk('fullName');
    hide('nameErr');
    show('nameOk');
  } else {
    setErr('fullName');
    show('nameErr');
    hide('nameOk');
  }
  return ok;
}

// 2. Email — standard format check
function vEmail() {
  const ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test($('emailId').value.trim());
  if (ok) {
    setOk('emailId');
    hide('emailErr');
    show('emailOk');
  } else {
    setErr('emailId');
    show('emailErr');
    hide('emailOk');
  }
  return ok;
}

// 3. Password — min 8 chars + uppercase + number + special char
function vPwd() {
  const val = $('pwd').value;

  // Show / hide strength bar
  $('strWrap').style.display = val.length > 0 ? 'block' : 'none';

  // Calculate strength score (0–4)
  let score = 0;
  if (val.length >= 8)           score++;
  if (/[A-Z]/.test(val))         score++;
  if (/[0-9]/.test(val))         score++;
  if (/[^A-Za-z0-9]/.test(val))  score++;

  const levels = [
    { w: '25%',  c: '#ef4444', t: 'Weak'   },
    { w: '50%',  c: '#f97316', t: 'Fair'   },
    { w: '75%',  c: '#eab308', t: 'Good'   },
    { w: '100%', c: '#22c55e', t: 'Strong' },
  ];
  const lvl = levels[Math.max(0, score - 1)];

  $('strFill').style.width      = lvl ? lvl.w : '0%';
  $('strFill').style.background = lvl ? lvl.c : '#ef4444';
  $('strTxt').textContent        = lvl ? lvl.t : '';

  const ok = score >= 3 && val.length >= 8;
  if (ok) {
    setOk('pwd');
    hide('pwdErr');
  } else {
    setErr('pwd');
    show('pwdErr');
  }
  return ok;
}

// 4. Confirm Password — must match password field
function vCpwd() {
  const ok = $('cpwd').value.length > 0 && $('pwd').value === $('cpwd').value;
  if (ok) {
    setOk('cpwd');
    hide('cpwdErr');
    show('cpwdOk');
  } else {
    setErr('cpwd');
    show('cpwdErr');
    hide('cpwdOk');
  }
  return ok;
}

// 5. Gender — at least one checkbox selected (radio-like behaviour)
function handleGender(clicked) {
  // Uncheck all other gender options
  document.querySelectorAll('input[name="gender"]').forEach((cb) => {
    if (cb !== clicked) cb.checked = false;
  });
  const any = !!document.querySelector('input[name="gender"]:checked');
  any ? hide('genderErr') : show('genderErr');
  updateProgress();
  return any;
}

function vGender() {
  const any = !!document.querySelector('input[name="gender"]:checked');
  any ? hide('genderErr') : show('genderErr');
  return any;
}

// 6. Course — dropdown must have a value selected
function vCourse() {
  const ok = !!$('course').value;
  if (ok) {
    setOk('course');
    hide('courseErr');
  } else {
    setErr('course');
    show('courseErr');
  }
  return ok;
}

/* ── Live Validation (blur / input events) ───────────────── */
$('fullName').addEventListener('blur',  vName);
$('emailId').addEventListener('blur',   vEmail);
$('pwd').addEventListener('input',      vPwd);
$('cpwd').addEventListener('input',     vCpwd);
$('course').addEventListener('change',  vCourse);

/* ── Form Submit ─────────────────────────────────────────── */
$('regForm').addEventListener('submit', (e) => {
  e.preventDefault();

  // Run all validators and collect results
  const allValid =
    vName()   &
    vEmail()  &
    vPwd()    &
    vCpwd()   &
    vGender() &
    vCourse();

  if (allValid) {
    $('overlay').classList.add('show');
  } else {
    // Scroll to the first invalid field
    document.querySelector('.inp.err')
      ?.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }
});

/* ── Close Overlay & Reset Form ──────────────────────────── */
function closeOverlay() {
  $('overlay').classList.remove('show');
  $('regForm').reset();

  // Clear all validation state classes
  document.querySelectorAll('.inp').forEach((el) => el.classList.remove('ok', 'err'));
  document.querySelectorAll('.msg').forEach((el) => el.classList.remove('show'));

  // Reset strength bar and progress
  $('strWrap').style.display  = 'none';
  $('progFill').style.width   = '0%';
  $('progLabel').textContent  = '0%';
}
