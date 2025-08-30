# URL Shortener

A simple and elegant URL shortening service built with Flask and SQLite.

## Features

- 🔗 Convert long URLs to short, manageable links
- 💾 SQLite database for persistent storage
- 📊 Track access counts for each shortened URL
- 🎨 Beautiful, responsive web interface
- 📋 Copy shortened URLs and short codes to clipboard
- 🔍 View statistics for shortened URLs
- ✅ URL validation and error handling

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

## API Endpoints

### POST `/api/shorten`
Creates a shortened URL from a long URL.

**Request Body:**
```json
{
    "url": "https://example.com/very-long-url-path"
}
```

**Response:**
```json
{
    "original_url": "https://example.com/very-long-url-path",
    "short_url": "http://localhost:5000/a1b2c3d4",
    "short_code": "a1b2c3d4"
}
```

### GET `/<short_code>`
Redirects to the original URL when accessing a shortened link.

### GET `/api/stats/<short_code>`
Returns statistics for a shortened URL.

**Response:**
```json
{
    "short_code": "a1b2c3d4",
    "original_url": "https://example.com/very-long-url-path",
    "created_at": "2024-01-01 12:00:00",
    "access_count": 5
}
```

## How It Works

1. **URL Submission**: Users enter a long URL in the web interface
2. **Short Code Generation**: The system generates a unique 8-character code using MD5 hash
3. **Database Storage**: The mapping between short code and original URL is stored in SQLite
4. **Redirection**: When someone visits the short URL, they're automatically redirected to the original URL
5. **Tracking**: Access counts are incremented each time a short URL is visited

## Database Schema

The application uses SQLite with the following table structure:

```sql
CREATE TABLE urls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    short_code TEXT UNIQUE NOT NULL,
    original_url TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    access_count INTEGER DEFAULT 0
);
```

## File Structure

```
url-shortener/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── templates/          # HTML templates
│   └── index.html     # Main web interface
└── urls.db            # SQLite database (created automatically)
```

## Customization

- **Port**: Change the port in `app.py` by modifying the `app.run()` call
- **Short Code Length**: Modify the `generate_short_code()` function to change the length of generated codes
- **Styling**: Customize the CSS in `templates/index.html` to match your brand

## Troubleshooting

- **Port already in use**: Change the port number in `app.py`
- **Database errors**: Delete `urls.db` and restart the application
- **Template not found**: Ensure the `templates` folder exists and contains `index.html`

## Security Features

- URL validation to prevent malicious links
- SQL injection protection using parameterized queries
- Input sanitization and error handling

## Future Enhancements

- User authentication and account management
- Custom short codes
- URL expiration dates
- Analytics dashboard
- API rate limiting
- HTTPS support

## License

This project is open source and available under the MIT License.
