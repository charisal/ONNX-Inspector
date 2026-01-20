import onnx
from onnx import ModelProto
import sys


def inspect_onnx_metadata(onnx_path: str) -> None:
    """
    Prints metadata and versioning information given ONNX Model's path.
    """

#    model: ModelProto = onnx.load(onnx_path)

    model = onnx.load(onnx_path)

    print("\n=== ONNX Model Metadata ===\n")

    # Basic model information
    print(f"IR version: {model.ir_version}")
    print(f"Producer name: {model.producer_name}")
    print(f"Producer version: {model.producer_version}")
    print(f"Model domain: {model.domain}")
    print(f"Model version: {model.model_version}")
    print(f"Documentation string: {model.doc_string or 'N/A'}")

    # Opset information
    print("\n--- Opset Imports ---")
    for opset in model.opset_import:
        domain = opset.domain if opset.domain else "ai.onnx"
        print(f"Domain: {domain}, Opset version: {opset.version}")

    # Metadata properties (custom key-value pairs)
    print("\n--- Metadata Properties ---")
    if model.metadata_props:
        for prop in model.metadata_props:
            print(f"{prop.key}: {prop.value}")
    else:
        print("No custom metadata found.")

    print("\n=== End of Metadata ===\n")
    
    print("\n=== Advanced ONNX Fields ===\n")

    # Training info
    print("Training info:")
    if model.training_info:
        print(f"  Entries: {len(model.training_info)}")
    else:
        print("  None (inference-only model)")

    # Functions
    print("\nFunctions:")
    if model.functions:
        print(f"  Defined functions: {len(model.functions)}")
        for fn in model.functions:
            print(f"   - {fn.name} (domain: {fn.domain})")
    else:
        print("  None")

    # Device configurations (IR >= 11)
    print("\nDevice configurations:")
    if hasattr(model, "configuration") and model.configuration:
        print(f"  Configurations: {len(model.configuration)}")
    else:
        print("  None or IR version < 11")

    # Graph summary
    graph = model.graph
    print("\nGraph summary:")
    print(f"  Name: {graph.name}")
    print(f"  Nodes: {len(graph.node)}")
    print(f"  Inputs: {len(graph.input)}")
    print(f"  Outputs: {len(graph.output)}")
    print(f"  Initializers (weights): {len(graph.initializer)}")

    print("\n=== End of Advanced Fields ===\n")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python inspect_onnx_metadata.py <model.onnx>")
        sys.exit(1)
    onnx_path = sys.argv[1]
    inspect_onnx_metadata(onnx_path)


