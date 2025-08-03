# GenZ Translator

A Python application that translates regular English text into GenZ slang and vice versa.

## Features

- Translate regular English to GenZ slang
- Translate GenZ slang back to regular English
- Web-based interface for easy interaction
- Comprehensive slang dictionary
- Command-line interface option

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd genz_translator
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Web Interface
Run the Flask application:
```bash
python app.py
```
Then open your browser and navigate to `http://localhost:5000`

### Command Line
Use the translator module directly:
```bash
python translator.py
```

## Project Structure

- `app.py` - Flask web application
- `translator.py` - Core translation logic
- `slang_dict.json` - Dictionary of GenZ slang terms
- `requirements.txt` - Python dependencies
- `raw/input.txt` - Sample input data

## Requirements

- Python 3.7+
- Flask
- See `requirements.txt` for complete list

## Contributing

Feel free to contribute by adding new slang terms to the dictionary or improving the translation logic!

## License

This project is open source and available under the MIT License. 