// A tiny in-browser stand-in for @supabase/supabase-js, used by tests/check_accounts.py.
// State lives in localStorage ('__mock') so it survives page loads; role rules follow supabase/schema.sql loosely.
const K = '__mock';
const load = () => JSON.parse(localStorage.getItem(K) || 'null') || { users: [], profiles: [], progress: [], cfg: { id: 1, open: ['1.1', '2.1', '2.2'], require_login: false }, session: null, calls: [] };
const store = f => { const s = load(); const r = f(s); localStorage.setItem(K, JSON.stringify(s)); return r; };
const chans = [];
window.__mockPush = row => { store(s => Object.assign(s.cfg, row)); chans.forEach(c => c({ new: load().cfg })); };
const me = s => s.session && s.profiles.find(p => p.id === s.session.user.id);
const staff = s => { const p = me(s); return p && (p.role === 'teacher' || p.role === 'admin'); };
const rows = (s, table) => table === 'profiles' ? s.profiles : table === 'progress' ? s.progress : [s.cfg];
function query(table) {
  const q = { filters: [], op: 'select', patch: null, one: null };
  const run = () => store(s => {
    s.calls.push(table + ':' + q.op);
    let list = rows(s, table).filter(r => q.filters.every(([k, v]) => String(r[k]) === String(v)));
    const p = me(s);
    if (table === 'profiles' && q.op === 'select') list = list.filter(r => p && (r.id === p.id || staff(s)));
    if (table === 'progress' && q.op === 'select') list = list.filter(r => p && (r.user_id === p.id || staff(s)));
    if (q.op === 'update') {
      if (table === 'site_config' && !staff(s)) list = [];
      if (table === 'profiles') { list = list.filter(r => p && (r.id === p.id || p.role === 'admin'));
        if ('role' in q.patch && list.some(r => r.id === p.id)) return { data: null, error: { message: 'you cannot change your own role' } }; }
      list.forEach(r => Object.assign(r, q.patch));
      if (table === 'site_config') setTimeout(() => chans.forEach(c => c({ new: load().cfg })), 0);
    }
    if (q.op === 'upsert') { if (!p) return { data: null, error: { message: 'rls' } };
      const ex = s.progress.find(r => r.user_id === q.patch.user_id); if (ex) Object.assign(ex, q.patch); else s.progress.push(q.patch); list = [q.patch]; }
    const data = JSON.parse(JSON.stringify(list));
    if (q.one === 'single') return data.length === 1 ? { data: data[0], error: null } : { data: null, error: { message: 'not one row' } };
    if (q.one === 'maybe') return { data: data[0] || null, error: null };
    return { data, error: null };
  });
  const b = {
    select() { return b; }, eq(k, v) { q.filters.push([k, v]); return b; },
    update(p) { q.op = 'update'; q.patch = p; return b; }, upsert(p) { q.op = 'upsert'; q.patch = p; return b; },
    single() { q.one = 'single'; return b; }, maybeSingle() { q.one = 'maybe'; return b; },
    then(res, rej) { return Promise.resolve().then(run).then(res, rej); } };
  return b;
}
// returning from Google is a full page load, even when only the #fragment differs
const back = url => setTimeout(() => { history.replaceState(null, '', url); location.reload(); }, 0);
export function createClient() {
  const listeners = [];
  return {
    from: query,
    rpc: async n => { store(s => { s.calls.push('rpc:' + n); const p = me(s); if (p) p.last_seen = new Date().toISOString(); }); return { data: null, error: null }; },
    channel: () => { const c = { on(_e, _f, cb) { chans.push(cb); return c; }, subscribe() { return c; } }; return c; },
    auth: {
      getSession: async () => ({ data: { session: load().session } }),
      onAuthStateChange: cb => { listeners.push(cb); return { data: { subscription: { unsubscribe() {} } } }; },
      // Stand-in for the Google round trip: the account to "choose" is localStorage '__mockGoogle'
      // ({email, name} or {error}). Like the real thing, a first sign-in creates the profile from the
      // Google name (supabase/schema.sql, handle_new_user), then the browser returns to redirectTo.
      signInWithOAuth: async ({ provider, options }) => {
        const g = JSON.parse(localStorage.getItem('__mockGoogle') || 'null') || { email: 'ali@gmail.com', name: 'Ali Valiyev' };
        const to = (options && options.redirectTo) || location.href.split('#')[0];
        if (g.error) { back(to + '?error=access_denied&error_description=' + encodeURIComponent(g.error)); return { data: { provider }, error: null }; }
        store(s => {
          s.calls.push('oauth:' + provider);
          let u = s.users.find(x => x.email === g.email);
          if (!u) { u = { id: 'u' + (s.users.length + 1), email: g.email }; s.users.push(u);
            s.profiles.push({ id: u.id, email: g.email, full_name: g.name || '', student_group: '', role: 'student', created_at: new Date().toISOString(), last_seen: null }); }
          s.session = { user: { id: u.id, email: g.email } }; });
        back(to + '#access_token=mock&token_type=bearer');
        return { data: { provider, url: 'https://accounts.google.com/mock' }, error: null }; },
      signOut: async () => { store(s => { s.session = null; }); return { error: null }; } } };
}
