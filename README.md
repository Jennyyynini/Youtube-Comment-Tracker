# YouTube Comment Mention Counter

#### Description:

This project is a Python-based tool that analyzes comments from a specific YouTube video and counts how many times each specified name is mentioned. It is built using the YouTube Data API and is to help users see how often certain individuals are referenced in the comment section of a video. This is intended for analyzing feedback or tracking popularity with different members of a group or band, such as in fan videos, or performances.

---

## Features

- **User Input for Names**: Accepts a comma-separated list of names from the user.
- **YouTube Comment Extraction**: Fetches all comments and replies from a provided YouTube video URL using the official YouTube Data API.
- **Case-Insensitive Matching**: Searches for mentions of each name in a case-insensitive manner.
- **Mention Counter**: Displays how many times each name is mentioned in the comments.
- **Handles Edge Cases**: Checks for invalid video URLs and handles videos with no comments as well.

---

## Files Included

- **`project.py`**: This is the primary script that runs the entire program. It:
  - Prompts the user for names and a full YouTube video URL.
  - Calls helper functions to extract the video ID, fetch all comments, and count name mentions.
  - Prints the results to the console nicely.

- **`requirements.txt`**: Lists the external library (`google-api-python-client`) required to run this project. Users can install the necessary dependencies with `pip install -r requirements.txt`.

- **`README.md`**: Provides an overview of the project, how it works, and the files involved.

---

## How It Works

1. The user is prompted to enter a list of names separated by commas.
2. The user is then prompted to enter a full YouTube video URL.
3. The script extracts the video ID from the URL using regular expressions.
4. The YouTube API is called to fetch all comments (both top-level and replies) from the video.
5. The script loops through each name and counts how many times it appears in the comments.
6. The results are printed to the console in a clear summary.

---

## Design Decisions

One important design choice was how to handle YouTube URLs and extract video IDs. Rather than relying on manual slicing or fragile parsing, a regular expression was used to robustly extract the video ID from most standard YouTube URLs.

Another design choice involved case-insensitive matching of names. To ensure fair and accurate counting regardless of how commenters capitalize names, both the name and comment text are converted to lowercase before matching.

Using the official `google-api-python-client` package allows reliable access to YouTube's comment data, though this requires an API key. The script is built in a way that can be easily extended—for example, to generate a report or analyze sentiment in the comments.

Error handling is minimal but functional; if no comments are found or the URL is invalid, the user is notified instead of the script crashing.

---

## Future Improvements

- Add sentiment analysis to categorize mentions as positive, negative, or neutral.
- Support for additional YouTube URL formats (e.g., shortened `youtu.be` links).
- Support for multiple nicknames for the same member and count accordingly. 
- Export results to a CSV or JSON file.
- Add a graphical user interface (GUI) using Tkinter or a web framework like Flask.

---

## Requirements

- Python 3.7+
- YouTube Data API key
- Install dependencies via:

  ```bash
  pip install -r requirements.txt
