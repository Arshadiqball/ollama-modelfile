# Ollama Modelfile

Build an Ollama Modelfile. It names the base model, the system prompt, and the temperature.

People look this up as `ollama modelfile github` when they want source code they can run, read, and change.

## Features

- The base model name is required.
- Temperature stays between 0 and 1.
- The system prompt is quoted.
- The file starts with FROM.

## Quick start

```bash
python ollama_modelfile.py
python test_ollama_modelfile.py
```

## Example

```python
from ollama_modelfile import render
print(render("llama3.2", "Be brief.", 0.2).splitlines()[0])
```

## How it fits together

render() returns the Modelfile text. Save it and pass it to ollama create.

## Limits

Ollama still has to be installed to create the model. This file only writes the Modelfile.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
