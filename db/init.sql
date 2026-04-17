

CREATE TABLE IF NOT EXISTS users (
    id       SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    email    VARCHAR(200) UNIQUE NOT NULL,
    password VARCHAR(200) NOT NULL,   
    role     VARCHAR(50)  DEFAULT 'user',
    created_at TIMESTAMP DEFAULT NOW()
);

INSERT INTO users (username, email, password, role)
VALUES ('admin', 'admin@hackandfix.com', 'SuperSecretPass123!', 'admin')
ON CONFLICT DO NOTHING;

CREATE TABLE IF NOT EXISTS api_keys (
    id         SERIAL PRIMARY KEY,
    user_id    INT REFERENCES users(id),
    key_value  VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Seed a demo API key
INSERT INTO api_keys (user_id, key_value)
VALUES (1, 'demo-api-token-abc123xyz')
ON CONFLICT DO NOTHING;
