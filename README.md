# HTTP Header Analyzer

A simple Python script that sends an HTTP HEAD request to a specified URL and prints the response headers. It's useful for quickly inspecting HTTP headers without downloading the response body.

## Features

- Sends a HEAD request and displays all response headers.
- Automatically prepends `http://` if the URL does not include a scheme.
- Uses only the Python standard library (`urllib`), so no external dependencies.
- Provides clear usage instructions and error handling.

## Usage

Run the script with a URL as an argument:

```bash
python http_header_analyzer.py https://example.com
python http_header_analyzer.py example.com
```

If you omit the scheme (`http://` or `https://`), the script will assume `http://`. The headers will be printed line by line.

## Disclaimer

This tool is for educational purposes and quick header inspection. It does not perform any request body retrieval or follow redirects. Use responsibly and respect the target server's policies.
