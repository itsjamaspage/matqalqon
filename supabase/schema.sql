-- MatQalqon accounts, roles, teacher locks and progress (Supabase).
-- Run this whole file once in Supabase: SQL Editor -> New query -> paste -> Run.
-- It is safe to run again: it only creates what is missing and replaces functions and policies.
--
-- Roles:  student (default for every new account)
--         teacher (opens and closes topics, sees students' progress)
--         admin   (everything a teacher can do, plus changing roles and blocking accounts)
--         blocked (can sign in but sees nothing beyond the open topics; progress is not saved)
-- After you sign up on the website, make yourself admin (put your own email in):
--   update public.profiles set role = 'admin' where email = 'you@example.com';

-- ---------- tables ----------
create table if not exists public.profiles (
  id          uuid primary key references auth.users (id) on delete cascade,
  email       text not null,
  full_name   text not null default '',
  student_group text not null default '',
  role        text not null default 'student' check (role in ('student', 'teacher', 'admin', 'blocked')),
  created_at  timestamptz not null default now(),
  last_seen   timestamptz
);

create table if not exists public.site_config (
  id            int primary key default 1 check (id = 1),
  open          text[] not null default '{}',
  require_login boolean not null default false,
  updated_at    timestamptz not null default now(),
  updated_by    uuid references auth.users (id) on delete set null
);
-- default: chapters I-III open (the same as the website build)
-- subsections the teacher has taught (e.g. '1.1.2'); students' practice uses only these (added December 2026, safe to re-run)
alter table public.site_config add column if not exists taught text[] not null default '{}';

insert into public.site_config (id, open) values (1, array[
  '1.1','2.1','2.2','2.3','2.4','2.5','2.6','2.7','2.8','2.9','3.1','3.2','3.3','3.4','3.5','3.6'])
on conflict (id) do nothing;

create table if not exists public.progress (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  data       jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

-- ---------- helpers (security definer, so policies can read roles without recursion) ----------
create or replace function public.my_role() returns text
language sql stable security definer set search_path = public as $$
  select coalesce((select role from public.profiles where id = auth.uid()), 'anon')
$$;
create or replace function public.is_staff() returns boolean
language sql stable security definer set search_path = public as $$
  select public.my_role() in ('teacher', 'admin')
$$;
create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select public.my_role() = 'admin'
$$;

-- a profile row for every new account (name and group come from the sign-up form)
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id, email, full_name, student_group)
  values (new.id, coalesce(new.email, ''),
          left(coalesce(new.raw_user_meta_data ->> 'full_name', ''), 80),
          left(coalesce(new.raw_user_meta_data ->> 'student_group', ''), 40))
  on conflict (id) do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- only an admin may change role or email; nobody may change id or created_at
create or replace function public.guard_profile() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.id <> old.id or new.created_at <> old.created_at then
    raise exception 'id and created_at cannot change';
  end if;
  if (new.role <> old.role or new.email <> old.email) and not public.is_admin()
     and auth.uid() is not null then          -- auth.uid() is null in the SQL editor (service role)
    raise exception 'only an admin can change role or email';
  end if;
  if new.role <> old.role and new.id = auth.uid() then
    raise exception 'you cannot change your own role';
  end if;
  new.full_name := left(new.full_name, 80);
  new.student_group := left(new.student_group, 40);
  return new;
end $$;
drop trigger if exists profiles_guard on public.profiles;
create trigger profiles_guard before update on public.profiles
  for each row execute function public.guard_profile();

-- stamp who changed the locks and when
create or replace function public.stamp_config() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  new.updated_at := now();
  new.updated_by := auth.uid();
  return new;
end $$;
drop trigger if exists site_config_stamp on public.site_config;
create trigger site_config_stamp before update on public.site_config
  for each row execute function public.stamp_config();

-- record when a signed-in user last opened the app
create or replace function public.touch_last_seen() returns void
language sql security definer set search_path = public as $$
  update public.profiles set last_seen = now() where id = auth.uid()
$$;

-- ---------- row-level security ----------
alter table public.profiles    enable row level security;
alter table public.site_config enable row level security;
alter table public.progress    enable row level security;

drop policy if exists "profiles: read own or staff" on public.profiles;
create policy "profiles: read own or staff" on public.profiles
  for select to authenticated using (id = auth.uid() or public.is_staff());
drop policy if exists "profiles: update own or admin" on public.profiles;
create policy "profiles: update own or admin" on public.profiles
  for update to authenticated using (id = auth.uid() or public.is_admin())
  with check (id = auth.uid() or public.is_admin());

drop policy if exists "config: everyone reads" on public.site_config;
create policy "config: everyone reads" on public.site_config
  for select to anon, authenticated using (true);
drop policy if exists "config: staff writes" on public.site_config;
create policy "config: staff writes" on public.site_config
  for update to authenticated using (public.is_staff()) with check (public.is_staff());

drop policy if exists "progress: read own or staff" on public.progress;
create policy "progress: read own or staff" on public.progress
  for select to authenticated using (user_id = auth.uid() or public.is_staff());
drop policy if exists "progress: insert own" on public.progress;
create policy "progress: insert own" on public.progress
  for insert to authenticated with check (user_id = auth.uid() and public.my_role() <> 'blocked');
drop policy if exists "progress: update own" on public.progress;
create policy "progress: update own" on public.progress
  for update to authenticated using (user_id = auth.uid() and public.my_role() <> 'blocked')
  with check (user_id = auth.uid());

-- ---------- grants ----------
grant usage on schema public to anon, authenticated;
grant select on public.site_config to anon, authenticated;
grant update (open, require_login, taught) on public.site_config to authenticated;
grant select on public.profiles to authenticated;
grant update (full_name, student_group, role) on public.profiles to authenticated;
grant select, insert, update on public.progress to authenticated;
grant execute on function public.my_role(), public.is_staff(), public.is_admin(), public.touch_last_seen() to authenticated;
revoke execute on function public.touch_last_seen() from anon;

-- ---------- live updates of the lock list ----------
do $$ begin
  if exists (select 1 from pg_publication where pubname = 'supabase_realtime')
     and not exists (select 1 from pg_publication_tables
                     where pubname = 'supabase_realtime' and schemaname = 'public' and tablename = 'site_config') then
    execute 'alter publication supabase_realtime add table public.site_config';
  end if;
end $$;
