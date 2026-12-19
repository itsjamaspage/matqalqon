// ===== accounts on the website (Supabase): account chip, teacher mode by role, live locks, progress sync =====
// Active only when config.js holds a Supabase URL and anon key, and not inside claude.ai (that copy uses claude.use('db')).
// app.js calls accountLocks() at start; it returns true when Supabase took over the lock list.
const AU = {
  uz: { signIn: 'Kirish', admin: 'Boshqaruv', needH: 'Avval tizimga kiring', needP: "O'qituvchi bu saytni faqat ro'yxatdan o'tgan talabalar uchun ochgan.", needB: 'Kirish yoki ro\'yxatdan o\'tish', blockedH: 'Hisobingiz bloklangan', blockedP: "O'qituvchiga murojaat qiling.", out: 'Chiqish', synced: 'Natijalaringiz hisobingizga saqlandi' },
  ru: { signIn: 'Войти', admin: 'Управление', needH: 'Сначала войдите', needP: 'Преподаватель открыл сайт только для зарегистрированных студентов.', needB: 'Войти или зарегистрироваться', blockedH: 'Ваш аккаунт заблокирован', blockedP: 'Обратитесь к преподавателю.', out: 'Выйти', synced: 'Ваши результаты сохранены в аккаунте' },
  en: { signIn: 'Sign in', admin: 'Admin', needH: 'Please sign in first', needP: 'Your teacher has opened this site to registered students only.', needB: 'Sign in or sign up', blockedH: 'Your account is blocked', blockedP: 'Please contact your teacher.', out: 'Sign out', synced: 'Your progress is saved to your account' } };
const au = k => AU[B.LANG][k];
const ACC = { sb: null, user: null, prof: null, cfg: null, timer: null };
const isStaff = () => !!ACC.prof && (ACC.prof.role === 'teacher' || ACC.prof.role === 'admin');
const sbConf = () => { const c = window.MQ_CONFIG || {}; return c.supabaseUrl && c.supabaseAnonKey ? c : null; };

function accChip() {
  let el = $('acctB'); const keys = document.querySelector('#left .lfoot .keys');
  if (!el && keys) { el = document.createElement('span'); el.id = 'acctB'; el.className = 'acct'; keys.prepend(el); }
  if (!el) return;
  const nm = ACC.prof ? (ACC.prof.full_name || ACC.prof.email) : '';
  el.innerHTML = (ACC.user ? `<a class="keyB" href="login.html" title="${B.esc(ACC.prof ? ACC.prof.email : '')}">👤 <span>${B.esc(nm.split(' ')[0] || '…')}</span></a>` : `<a class="keyB" href="login.html">👤 <span>${au('signIn')}</span></a>`)
    + (isStaff() ? `<a class="keyB" href="admin.html">⚙ <span>${au('admin')}</span></a>` : '');
}
function gate() {
  const need = ACC.cfg && ACC.cfg.require_login, blocked = ACC.prof && ACC.prof.role === 'blocked';
  let g = $('acctGate');
  if (!(need && (!ACC.user || blocked))) { if (g) g.remove(); return; }
  if (!g) { g = document.createElement('div'); g.id = 'acctGate'; document.body.appendChild(g); }
  g.innerHTML = `<div class="lc"><div class="lci">${blocked ? '⛔' : '👤'}</div><h3>${blocked ? au('blockedH') : au('needH')}</h3><p>${blocked ? au('blockedP') : au('needP')}</p><a class="nextB" href="login.html">${blocked ? au('out') : au('needB')} ›</a></div>`;
}
function relabel() { accChip(); gate(); }

// mimics the claude.ai db interface used by saveLocks() and the 🔑 button in app.js
const SBDB = { doc: p => ({ set: async d => {
  if (p === 'config/teacher') { if (!isStaff()) throw new Error('not staff'); return; }
  if (p === 'config/locks') {
    const row = { open: d.open }; if (ACC.cfg && Array.isArray(ACC.cfg.taught) && Array.isArray(d.taught)) row.taught = d.taught;   // the taught column exists once supabase/schema.sql has been run again
    const { data, error } = await ACC.sb.from('site_config').update(row).eq('id', 1).select('id');
    if (error || !data || !data.length) throw error || new Error('not saved'); return; }
  throw new Error('unknown doc ' + p);
} }) };

async function syncProgress() {
  const { data: row, error } = await ACC.sb.from('progress').select('data').eq('user_id', ACC.user.id).maybeSingle();
  if (error) return;
  const S = B.S, r = row && row.data, before = JSON.stringify([S.done, S.seen, S.xp]);
  if (r) {
    S.done = Object.assign({}, r.done || {}, S.done);
    S.seen = Object.assign({}, r.seen || {}, S.seen);
    S.xp = Math.max(S.xp || 0, r.xp || 0);
    if ((r.ts || 0) > (S.ts || 0)) { S.streak = r.streak || 0; S.last = r.last || ''; }
  }
  B.onSave = S2 => { clearTimeout(ACC.timer); ACC.timer = setTimeout(() => {
    ACC.sb.from('progress').upsert({ user_id: ACC.user.id, data: JSON.parse(JSON.stringify(S2)), updated_at: new Date().toISOString() }).then(() => {}, () => {}); }, 1200); };
  if (!r || JSON.stringify([S.done, S.seen, S.xp]) !== before || JSON.stringify([r.done, r.seen, r.xp]) !== JSON.stringify([S.done, S.seen, S.xp])) B.save();
  if (B.refresh) B.refresh(); renderList();
}

async function accountLocks() {
  const c = sbConf(); if (!c) return false;
  try {
    const { createClient } = await import('@supabase/supabase-js');
    ACC.sb = createClient(c.supabaseUrl, c.supabaseAnonKey, { auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: false } });
    const { data: cfg, error } = await ACC.sb.from('site_config').select('*').eq('id', 1).single();   // open, require_login and (newer schema) taught
    if (error || !cfg) return false;
    ACC.cfg = cfg; LOCK.db = SBDB; lockSet(cfg.open || []); taughtSet(cfg.taught);
    const { data: { session } } = await ACC.sb.auth.getSession();
    ACC.user = session ? session.user : null;
    if (ACC.user) {
      const { data: prof } = await ACC.sb.from('profiles').select('id,email,full_name,role').eq('id', ACC.user.id).maybeSingle();
      ACC.prof = prof || null;
      ACC.sb.rpc('touch_last_seen').then(() => {}, () => {});
    }
    relabel();
    if (isStaff() && localStorage.getItem('matqalqon-teacher') === '1') { LOCK.teacher = true; renderList(); lockView(); }
    if (ACC.user && ACC.prof && ACC.prof.role !== 'blocked') syncProgress().catch(() => {});
    const orig = $('keyB').onclick;   // the 🔑 button: signed-out visitors go to the sign-in page first
    $('keyB').onclick = () => { if (!LOCK.teacher && !ACC.user) { location.href = 'login.html?next=teacher'; return; } return orig(); };
    ACC.sb.channel('site_config').on('postgres_changes', { event: 'UPDATE', schema: 'public', table: 'site_config' }, p => {
      const d = p.new || {}; ACC.cfg = Object.assign({}, ACC.cfg, d);
      if (Array.isArray(d.open) && !LOCK.saving && !LOCK.pending) { lockSet(d.open); taughtSet(d.taught); }
      gate();
    }).subscribe();
    document.querySelector('.lang').addEventListener('click', () => setTimeout(relabel, 0));
    return true;
  } catch (e) { return false; }
}
