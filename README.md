# Social Content Bot

Automatically generate and publish Instagram content from structured JSON data.

This project was originally built to automate daily Turkish vocabulary posts for a Turkish speaking club.

## Features

- Random content selection
- Automatic image retrieval from Unsplash
- Image generation with Pillow
- Automatic caption generation
- Cloudinary image hosting
- Automatic publishing via Instagram Graph API

## Example Content Definition

```json
{
  "word": "Hayal",
  "translation": "Dream",
  "level": "B1",
  "example": "Hayaller bazen gerçeğe dönüşür.",
  "image_query": "person dreaming"
}
```

The `image_query` field is optional.

If it is missing, the project uses the English translation as the image search query.

Example:

```json
{
  "word": "Güneş",
  "translation": "Sun",
  "level": "A1",
  "example": "Güneş sabah erkenden doğdu."
}
```

This automatically becomes:

```text
image_query = "Sun"
```

## Processing Pipeline

```text
words.json
    ↓
Random word selection
    ↓
Unsplash image retrieval
    ↓
Image generation
    ↓
Caption generation
    ↓
Cloudinary upload
    ↓
Instagram publishing
```

## Project Structure

```text
social-content-bot/
│
├── assets/
├── data/
│   ├── words.json
│   └── hashtags.json
│
├── output/
│
├── src/
│   ├── caption_generator.py
│   ├── cloudinary_uploader.py
│   ├── image_fetcher.py
│   ├── image_generator.py
│   ├── instagram_publisher.py
│   └── word_selector.py
│
├── .env.example
├── .gitignore
├── app.py
├── LICENSE
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/hanificetinkaya/social-content-bot.git
cd social-content-bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
UNSPLASH_ACCESS_KEY=

CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=

INSTAGRAM_ACCESS_TOKEN=
INSTAGRAM_USER_ID=
```

## Usage

Run the application:

```bash
python app.py
```

The application will:

1. Select a random content item from `words.json`
2. Retrieve a matching image from Unsplash
3. Generate an Instagram-ready image
4. Generate a caption
5. Upload the image to Cloudinary
6. Publish the post to Instagram

## Design Decisions

### Random Selection Instead of Sequential Ordering

A sequential approach was considered but random selection was intentionally chosen.

Repeated exposure is an important part of language learning and seeing the same word multiple times with different images can improve retention.

For this reason, duplicate words are considered reinforcement rather than repetition.

### Concrete vs Abstract Concepts

Concrete nouns work very well with stock photography.

Examples:

- Sun
- Dog
- Forest
- Book
- Coffee

Abstract concepts usually require custom image queries.

Examples:

- Freedom → `person feeling free`
- Happiness → `happy people laughing`
- Dream → `person dreaming`
- Courage → `person overcoming fear`

## Example Output

Input:

```json
{
  "word": "Hayal",
  "translation": "Dream",
  "level": "B1",
  "example": "Hayaller bazen gerçeğe dönüşür.",
  "image_query": "person dreaming"
}
```

Output:

- Generated Instagram image
- Generated caption
- Published Instagram post

## License

This project is licensed under the MIT License.