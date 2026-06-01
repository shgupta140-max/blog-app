--- /docker-entrypoint-initdb.d/init.sql --- 

-- Table: users (To track authors)
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table: blog_posts
CREATE TABLE IF NOT EXISTS blog_posts (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    slug VARCHAR(200) UNIQUE NOT NULL, -- URL-friendly version of the title
    summary VARCHAR(500),
    content TEXT NOT NULL,
    category VARCHAR(50) DEFAULT 'General',
    author_id INT REFERENCES users(id) ON DELETE SET NULL,
    status VARCHAR(20) DEFAULT 'Published', -- e.g., 'Draft', 'Published'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample author data
INSERT INTO users (username, email) 
VALUES ('sgupta140', 'satwik@example.com')
ON CONFLICT DO NOTHING;

-- Insert a sample blog post mapped to author_id 1
INSERT INTO blog_posts (title, slug, summary, content, category, author_id)
VALUES (
    'Demystifying Container Networking', 
    'demystifying-container-networking', 
    'A deep dive into bridge networks, overlay networks, and how containers talk across hosts.',
    'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Core networking concepts dictate that packets traveling through virtual interfaces map directly back to bridges created by the daemon engine...',
    'DevOps',
    1
);
