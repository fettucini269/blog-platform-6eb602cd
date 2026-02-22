"""Flask blog application with PostgreSQL backend."""
import os
from flask import Flask, render_template, jsonify
import asyncpg
import asyncio
from datetime import datetime

app = Flask(__name__)

# Database configuration from environment variables
DB_CONFIG = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "port": int(os.getenv("POSTGRES_PORT", "5432")),
    "user": os.getenv("POSTGRES_USER", "postgres"),
    "password": os.getenv("POSTGRES_PASSWORD", ""),
    "database": os.getenv("POSTGRES_DB", "blogdb"),
}


async def get_db_connection():
    """Get database connection."""
    return await asyncpg.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"],
        ssl='require'
    )


async def init_database():
    """Initialize database with posts table."""
    conn = await get_db_connection()
    try:
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id SERIAL PRIMARY KEY,
                title VARCHAR(200) NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Add sample posts if table is empty
        count = await conn.fetchval('SELECT COUNT(*) FROM posts')
        if count == 0:
            sample_posts = [
                ("Welcome to Our Blog!", "This is the first post on our amazing blog platform."),
                ("Getting Started", "Learn how to use this blog platform effectively."),
                ("About Us", "This blog is powered by Indiecloud and PostgreSQL."),
            ]
            for title, content in sample_posts:
                await conn.execute(
                    'INSERT INTO posts (title, content) VALUES ($1, $2)',
                    title, content
                )
    finally:
        await conn.close()


@app.route("/")
def index():
    """Render the main page."""
    return render_template("index.html")


@app.route("/health")
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "timestamp": datetime.utcnow().isoformat()})


@app.route("/api/posts")
def get_posts():
    """Get all blog posts."""
    async def fetch_posts():
        conn = await get_db_connection()
        try:
            posts = await conn.fetch(
                'SELECT id, title, content, created_at FROM posts ORDER BY created_at DESC'
            )
            return [dict(post) for post in posts]
        finally:
            await conn.close()
    
    posts = asyncio.run(fetch_posts())
    # Convert datetime objects to strings
    for post in posts:
        if 'created_at' in post and post['created_at']:
            post['created_at'] = post['created_at'].isoformat()
    
    return jsonify(posts)


if __name__ == "__main__":
    # Initialize database on startup
    asyncio.run(init_database())
    
    # Run the Flask app
    port = int(os.getenv("PORT", "3000"))
    app.run(host="0.0.0.0", port=port, debug=False)
