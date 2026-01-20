# ONNX Inspector

A Python utility for inspecting and displaying metadata from ONNX model files.

## Overview

ONNX Inspector is a simple command-line tool that extracts and displays comprehensive metadata and structural information from ONNX (Open Neural Network Exchange) model files. It provides insights into model versioning, producer information, opset versions, custom metadata, and graph structure.

> **Learn more about ONNX**: For a detailed explanation of ONNX and cross-platform machine learning deployment, read the blog post: [ONNX: One Model Format for Cross-Platform Machine Learning Deployment](https://serkanaytekin.com/onnx-one-model-format-for-cross-platform-machine-learning-deployment/)

## Features

- **Basic Metadata**: Extract IR version, producer name/version, model domain, and documentation
- **Opset Information**: View imported opsets and their versions for different domains
- **Custom Metadata**: Display any custom key-value metadata properties embedded in the model
- **Advanced Fields**: Inspect training info, custom functions, and device configurations
- **Graph Summary**: Quick overview of the model's graph structure including nodes, inputs, outputs, and initializers

## Requirements

- Python 3.13
- ONNX library

## Installation

1. Clone or download this repository
2. Install the required dependency:

```bash
pip install onnx
```

## Usage

### Command Line

```bash
python onnxInspector.py <path_to_model.onnx>
```

### Example

```bash
python onnxInspector.py C:/....model.onnx
```

### As a Module

```python
from onnxInspector import inspect_onnx_metadata

# Inspect a model
inspect_onnx_metadata("path/to/your/model.onnx")
```

## Output

The tool provides output in organized sections:

### 1. ONNX Model Metadata
- IR version
- Producer name and version
- Model domain and version
- Documentation string

### 2. Opset Imports
- Domain names
- Opset versions for each domain

### 3. Metadata Properties
- Custom key-value pairs (if any)

### 4. Advanced ONNX Fields
- Training information
- Custom functions
- Device configurations (IR >= 11)

### 5. Graph Summary
- Graph name
- Number of nodes
- Input/output counts
- Initializer (weights) count

## Example Output

```
=== ONNX Model Metadata ===

IR version: 9
Producer name: pytorch
Producer version: 2.0.1
Model domain: ai.onnx
Model version: 1
Documentation string: N/A

--- Opset Imports ---
Domain: ai.onnx, Opset version: 17

--- Metadata Properties ---
No custom metadata found.

=== End of Metadata ===

=== Advanced ONNX Fields ===

Training info:
  None (inference-only model)

Functions:
  None

Device configurations:
  None or IR version < 11

Graph summary:
  Name: torch_jit
  Nodes: 425
  Inputs: 3
  Outputs: 1
  Initializers (weights): 287

=== End of Advanced Fields ===
```

## Functions

### `inspect_onnx_metadata(onnx_path: str) -> None`

Loads an ONNX model from the specified path and prints detailed metadata and structural information.

**Parameters:**
- `onnx_path` (str): Path to the ONNX model file

**Returns:**
- None (prints to stdout)

## Use Cases

- **Model Verification**: Verify model format version and compatibility
- **Debugging**: Inspect model structure and metadata during development
- **Documentation**: Generate metadata documentation for model artifacts
- **Compliance**: Check producer information and versioning for model tracking
- **Analysis**: Understand model complexity through graph statistics

## License

This project is open source and available for use and modification.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Author

Created for inspecting ONNX models in development and production environments.
