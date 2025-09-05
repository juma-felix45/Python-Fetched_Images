# Ubuntu image fetcher (Challenge edition)

A Python tool for safely downloading and organizing images from the web, following the Ubuntu principles of **community, sharing, and respect**.  
This program supports downloading multiple images, prevents duplicates, and checks for common network/file issues.

## Features

- Fetch images from single or multiple URLs.
- Batch mode: Read URLs from a `.txt` file.
- Duplicate detection using SHA256 hashing.
- Automatic file extension detection from MIME type.
- Prevents downloading non-image content.
- Handles network errors, timeouts, and large files.
- Saves images in a dedicated `Fetched_Images` directory.
- Generates a final **summary report**:
  - Number of images downloaded
  - Duplicates skipped
  - Errors encountered
