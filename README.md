# Gemini AI Agent

A Python-based AI coding agent that can interact with a code project by listing files, reading file contents, writing files, and running Python scripts. The agent is designed to operate securely within a specified working directory and can be extended with additional functionality.

## Features

- **List files and directories**: View the structure and size of files in the working directory.
- **Read file content**: Retrieve the contents of a file, with safeguards for large files.
- **Write to files**: Safely create or overwrite files within the working directory.
- **Run Python files**: Execute Python scripts with optional command-line arguments.
- **Calculator Example**: Includes a sample calculator app with tests.

## Project Structure

```
.
├── calculator/
│   ├── calculator.py
│   ├── lorem.txt
│   ├── main.py
│   ├── pkg/
│   │   ├── calculator.py
│   │   ├── render.py
│   │   └── morelorem.txt
│   ├── test.py
│   └── tests.py
├── functions/
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   └── write_file.py
├── call_function.py
├── config.py
├── main.py
├── tests.py
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13+
- [google-genai](https://pypi.org/project/google-genai/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

Install dependencies:

```sh
pip install -r requirements.txt
# or, if using pyproject.toml:
pip install .
```

### Environment Setup

Create a `.env` file with your Gemini API key:

```
GEMINI_API_KEY=your_api_key_here
```

### Usage

Run the main agent:

```sh
python main.py "Your prompt here"
```

To run the calculator app:

```sh
cd calculator
python main.py "3 + 5"
```

To run calculator tests:

```sh
cd calculator
python tests.py
```

## Development

- Core agent logic: [main.py](main.py)
- Function implementations: [functions/](functions/)
- Calculator example: [calculator/](calculator/)

## License

MIT License

---

\*This project is for educational and
