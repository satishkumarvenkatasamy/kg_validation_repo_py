# kg_validation_repo_py

Lightweight Python scenario for testing knowledge-graph generation from source code. The codebase models a mini analytics platform with deep inheritance, cross-module orchestration, and rich function call patterns so that graph extractors can exercise `INHERITS`, `CALLS`, `INSTANTIATES`, and `IMPORTS` edges.

## Repository Contents
- `data_processing.py` – Numeric and tabular processing utilities built with NumPy, pandas, and Matplotlib. Defines `DataProcessor`, `DataFrameManager`, and `DataVisualizer` classes plus helper functions that create datasets and benchmark array operations.
- `hierarchy_classes.py` – Extended inheritance tree that showcases multiple derivation levels, alternative branches, Click-decorated constructors, and module-level helpers (`create_hierarchy_instance`, `print_global_statistics`). Ideal for validating `INHERITS`, `CALLS`, and `INSTANTIATES` edges inside a single module.
- `orchestrator.py` – Entry point that wires every class and function together. `ValidationOrchestrator` instantiates the hierarchy, drives processing/visualization tests, and emits a composite validation report. Running the module exercises most cross-module relationships.
- `expected_graph.json` – Canonical knowledge-graph summary describing the nodes, edges, and metrics a graph extractor should recover when analyzing this repository.

## Validation Workflow
1. **Hierarchy setup** – `ValidationOrchestrator._setup_hierarchy_instances` constructs each class from `hierarchy_classes.py`, populating global registries that make inheritance and instantiation edges visible.
2. **Data processing pipeline** – Data processors generate arrays, compute statistics, and mutate pandas DataFrames. These operations stress test method-call extraction on numerical code paths.
3. **Visualization stage** – `DataVisualizer` produces histograms and scatter plots, touching file-system and plotting APIs for richer call graphs.
4. **Integration tests** – Combined cache, DataFrame, and plotting flows validate that cross-module interactions (`hierarchy_classes` ↔ `data_processing`) are captured.
5. **Report generation** – `generate_validation_report` aggregates results so downstream tooling can match them against `expected_graph.json`.

## Using the Repository
- Execute `python orchestrator.py` to run the full workflow and trigger every key relationship. The output includes timing data and global statistics useful for spot-checking extraction results.
- When benchmarking a knowledge-graph generator, compare its output to `expected_graph.json` to confirm node/edge counts, inheritance depth, and other metrics.

## Design Highlights for Graph Extraction
- Deep inheritance chain with a branching subclass (`DerivedClass5a`) to test multiple `INHERITS` targets.
- Mixed decorators, class methods, static methods, and module-level functions to ensure comprehensive `CALLS` coverage.
- Rich import set (standard library, third-party, and local) to validate `IMPORTS` handling.
- Intentional logging, caching, and helper utilities that create numerous attribute accesses and instantiations for fine-grained relationship extraction.
