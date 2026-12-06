create table if not exists users(
    id uuid primary key default gen_random_uuid(),
    email text not null unique,
    password_hash text not null,
    created_at timestamptz not null default now()
);

create table if not exists categories(
    id integer generated always as identity primary key,
    name text not null unique
);

create table if not exists transactions(
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references users(id) on delete cascade,
    category_id integer references categories(id) on delete set null,
    amount numeric(12, 2) not null check(amount > 0),
    transaction_type text not null check(transaction_type in ('expense', 'income')),
    transaction_date date not null,
    merchant text,
    description text, 
    currency char not null default 'INR',
    created_at timestamptz not null default now()
);

create index if not exists idx_transactions_user_date on transactions(user_id, transaction_date);

create index if not exists idx_transactions_category on transactions(category_id);

create table if not exists investigations(
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references users(id) on delete cascade,
    current_month date not null,
    created_at timestamptz not null default now(),
);

create table if not exists agent_messages(
    id uuid primary key default gen_random_uuid(),
    investigation_id uuid not null references investigations(id) on delete cascade,
    role text not null check(role in ('user', 'assisstant')),
    content text not null,
    created_at timestamptz not null default now()
);

create index if not exists idx_investigations_user_created on investigations(user_id, created_at desc);

create index if not exists idx_agent_messages_investigation on agent_messages(investigation_id, created_at);