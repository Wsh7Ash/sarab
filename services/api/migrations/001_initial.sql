-- Initial MVP schema for Sarab
create table if not exists sensor_nodes (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists observations (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists classifications (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists tracks (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists track_updates (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists authorized_assets (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists simulated_alerts (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists model_cards (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
