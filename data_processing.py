"""
Data processing classes using numpy, pandas, and matplotlib.
Demonstrates scientific computing patterns for knowledge graph validation.

Contains:
- DataProcessor class with numpy operations
- DataFrameManager class with pandas operations  
- DataVisualizer class with matplotlib plotting
- Various data manipulation methods
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import datetime
import os
from typing import List, Dict, Optional, Tuple, Any, Union

# Global configuration
DEFAULT_FIGURE_SIZE: Tuple[int, int] = (10, 6)
SUPPORTED_FORMATS = ['png', 'jpg', 'svg', 'pdf']
data_processing_stats = {}


class DataProcessor:
    """Handles numeric data processing using NumPy."""
    
    # Class variables
    processor_count: int = 0
    default_dtype = np.float64
    
    def __init__(self, name: str = "processor", precision: str = "double"):
        """Initialize data processor with configuration."""
        self.name = name
        self.precision = precision
        self.created_at: datetime.datetime = datetime.datetime.now()
        self.operation_count: int = 0
        self.data_cache: Dict[str, np.ndarray] = {}
        
        DataProcessor.processor_count += 1
        
        # Local initialization variables
        init_message = f"DataProcessor '{name}' initialized with {precision} precision"
        print(init_message)
        
        # Set dtype based on precision
        if precision == "single":
            self.dtype = np.float32
        else:
            self.dtype = np.float64
    
    def create_random_data(self, shape: Tuple[int, ...], seed: Optional[int] = None) -> np.ndarray:
        """Create random data array with specified shape."""
        # Local variables for data generation
        if seed is not None:
            np.random.seed(seed)
        
        # Generate data with local variables
        random_data: np.ndarray = np.random.random(shape).astype(self.dtype)
        generation_time = datetime.datetime.now()
        
        # Cache the data with metadata
        cache_key = f"random_{shape}_{generation_time.timestamp()}"
        self.data_cache[cache_key] = random_data
        self.operation_count += 1
        
        # Local logging
        log_entry = f"Generated {shape} array with {random_data.nbytes} bytes"
        print(log_entry)
        
        return random_data
    
    def compute_statistics(self, data: np.ndarray) -> Dict[str, Union[float, int]]:
        """Compute comprehensive statistics for data array."""
        # Local computation variables
        start_time = datetime.datetime.now()
        
        # Statistical calculations with mixed variable declarations
        mean_value: float = np.mean(data)
        std_value = np.std(data)
        min_value: float = np.min(data)
        max_value = np.max(data)
        median_value: float = np.median(data)
        
        # Additional metrics without type annotations
        variance = np.var(data)
        total_elements = data.size
        non_zero_count = np.count_nonzero(data)
        
        # Compile results
        statistics: Dict[str, Union[float, int]] = {
            'mean': mean_value,
            'std': std_value,
            'min': min_value,
            'max': max_value,
            'median': median_value,
            'variance': variance,
            'count': total_elements,
            'non_zero': non_zero_count
        }
        
        # Local timing
        computation_time = datetime.datetime.now() - start_time
        statistics['computation_time_ms'] = computation_time.total_seconds() * 1000
        
        self.operation_count += 1
        return statistics
    
    def apply_transformation(self, data: np.ndarray, transform_type: str = "normalize") -> np.ndarray:
        """Apply various transformations to data."""
        # Local variables for transformation
        original_shape = data.shape
        transform_start = datetime.datetime.now()
        
        if transform_type == "normalize":
            # Z-score normalization
            data_mean = np.mean(data)
            data_std = np.std(data)
            if data_std != 0:
                transformed_data: np.ndarray = (data - data_mean) / data_std
            else:
                transformed_data = data.copy()
        
        elif transform_type == "minmax":
            # Min-max scaling
            data_min = np.min(data)
            data_max = np.max(data)
            data_range = data_max - data_min
            if data_range != 0:
                transformed_data = (data - data_min) / data_range
            else:
                transformed_data = data.copy()
        
        elif transform_type == "log":
            # Log transformation (handling negatives)
            transformed_data = np.log1p(np.abs(data))
        
        else:
            error_message = f"Unknown transformation: {transform_type}"
            raise ValueError(error_message)
        
        # Local result processing
        transform_duration = datetime.datetime.now() - transform_start
        cache_key = f"transform_{transform_type}_{transform_start.timestamp()}"
        self.data_cache[cache_key] = transformed_data
        
        success_message = f"Applied {transform_type} transformation in {transform_duration.total_seconds():.4f}s"
        print(success_message)
        
        self.operation_count += 1
        return transformed_data


class DataFrameManager:
    """Manages tabular data using pandas DataFrame."""
    
    # Class configuration
    max_memory_usage: int = 1024 * 1024 * 100  # 100MB
    default_index_name = "record_id"
    
    def __init__(self, name: str = "df_manager", auto_optimize: bool = True):
        """Initialize DataFrame manager."""
        self.name = name
        self.auto_optimize: bool = auto_optimize
        self.created_at = datetime.datetime.now()
        self.dataframes: Dict[str, pd.DataFrame] = {}
        self.operation_log: List[Dict] = []
        
        # Local setup
        setup_message = f"DataFrameManager '{name}' created"
        print(setup_message)
    
    def create_sample_dataframe(self, rows: int = 100, columns: List[str] = None) -> pd.DataFrame:
        """Create sample DataFrame with synthetic data."""
        # Local variables for data generation
        if columns is None:
            columns = ['feature_1', 'feature_2', 'feature_3', 'target']
        
        generation_start = datetime.datetime.now()
        
        # Generate sample data with mixed patterns
        data_dict: Dict[str, Any] = {}
        
        for col in columns:
            if col == 'target':
                # Target column with categories
                categories = ['A', 'B', 'C', 'D']
                data_dict[col] = np.random.choice(categories, size=rows)
            elif 'feature' in col:
                # Numeric features
                data_dict[col] = np.random.normal(0, 1, rows)
            else:
                # Generic numeric column
                data_dict[col] = np.random.random(rows)
        
        # Create DataFrame
        sample_df: pd.DataFrame = pd.DataFrame(data_dict)
        
        # Add timestamp column
        sample_df['created_at'] = pd.Timestamp.now()
        sample_df['row_id'] = range(len(sample_df))
        
        # Local caching and logging
        creation_time = datetime.datetime.now() - generation_start
        cache_key = f"sample_{rows}x{len(columns)}_{generation_start.timestamp()}"
        self.dataframes[cache_key] = sample_df
        
        log_entry = {
            'operation': 'create_sample',
            'rows': rows,
            'columns': len(columns),
            'timestamp': generation_start,
            'duration_ms': creation_time.total_seconds() * 1000
        }
        self.operation_log.append(log_entry)
        
        return sample_df
    
    def analyze_dataframe(self, df: pd.DataFrame, include_plots: bool = False) -> Dict[str, Any]:
        """Perform comprehensive DataFrame analysis."""
        # Local analysis variables
        analysis_start: datetime.datetime = datetime.datetime.now()
        
        # Basic info
        shape_info = df.shape
        column_names = list(df.columns)
        dtypes_info = df.dtypes.to_dict()
        
        # Statistical summary
        numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_columns = df.select_dtypes(exclude=[np.number]).columns.tolist()
        
        # Memory usage
        memory_usage = df.memory_usage(deep=True).sum()
        
        # Missing values analysis
        missing_values: pd.Series = df.isnull().sum()
        missing_percent = (missing_values / len(df) * 100).round(2)
        
        # Compile analysis results
        analysis_results: Dict[str, Any] = {
            'shape': shape_info,
            'columns': column_names,
            'dtypes': dtypes_info,
            'numeric_columns': numeric_columns,
            'categorical_columns': categorical_columns,
            'memory_usage_bytes': memory_usage,
            'missing_values': missing_values.to_dict(),
            'missing_percent': missing_percent.to_dict()
        }
        
        # Add descriptive statistics for numeric columns
        if numeric_columns:
            desc_stats = df[numeric_columns].describe()
            analysis_results['descriptive_stats'] = desc_stats.to_dict()
        
        # Local timing and logging
        analysis_duration = datetime.datetime.now() - analysis_start
        analysis_results['analysis_time_ms'] = analysis_duration.total_seconds() * 1000
        
        log_entry = {
            'operation': 'analyze',
            'shape': shape_info,
            'timestamp': analysis_start,
            'duration_ms': analysis_duration.total_seconds() * 1000
        }
        self.operation_log.append(log_entry)
        
        return analysis_results
    
    def filter_and_transform(self, df: pd.DataFrame, filters: Dict = None, 
                           transformations: Dict = None) -> pd.DataFrame:
        """Apply filters and transformations to DataFrame."""
        # Local processing variables
        process_start = datetime.datetime.now()
        result_df = df.copy()
        operations_applied = []
        
        # Apply filters
        if filters:
            for column, condition in filters.items():
                if column in result_df.columns:
                    if isinstance(condition, dict):
                        # Complex condition like {'operator': '>', 'value': 0}
                        operator = condition.get('operator', '>')
                        value = condition.get('value', 0)
                        
                        if operator == '>':
                            result_df = result_df[result_df[column] > value]
                        elif operator == '<':
                            result_df = result_df[result_df[column] < value]
                        elif operator == '==':
                            result_df = result_df[result_df[column] == value]
                        
                        filter_desc = f"{column} {operator} {value}"
                        operations_applied.append(filter_desc)
        
        # Apply transformations
        if transformations:
            for column, transform in transformations.items():
                if column in result_df.columns:
                    if transform == 'log':
                        result_df[column] = np.log1p(result_df[column].abs())
                    elif transform == 'square':
                        result_df[column] = result_df[column] ** 2
                    elif transform == 'normalize':
                        col_mean = result_df[column].mean()
                        col_std = result_df[column].std()
                        if col_std != 0:
                            result_df[column] = (result_df[column] - col_mean) / col_std
                    
                    transform_desc = f"{column}:{transform}"
                    operations_applied.append(transform_desc)
        
        # Local completion logging
        process_duration = datetime.datetime.now() - process_start
        completion_message = f"Applied operations: {', '.join(operations_applied)}"
        print(completion_message)
        
        return result_df


class DataVisualizer:
    """Creates visualizations using matplotlib."""
    
    # Class settings
    default_style: str = "seaborn"
    figure_counter: int = 0
    
    def __init__(self, name: str = "visualizer", output_dir: str = "plots"):
        """Initialize data visualizer."""
        self.name = name
        self.output_dir = output_dir
        self.created_at = datetime.datetime.now()
        self.plot_history: List[Dict] = []
        
        # Local setup
        if not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
                dir_message = f"Created output directory: {output_dir}"
                print(dir_message)
            except OSError as e:
                error_message = f"Failed to create directory {output_dir}: {e}"
                print(error_message)
        
        # Set matplotlib style
        try:
            plt.style.use(self.default_style)
        except OSError:
            # Style not available, use default
            style_message = f"Style '{self.default_style}' not available, using default"
            print(style_message)
    
    def create_histogram(self, data: np.ndarray, title: str = "Histogram", 
                        bins: int = 30, save: bool = True) -> str:
        """Create histogram plot."""
        # Local plotting variables
        plot_start = datetime.datetime.now()
        DataVisualizer.figure_counter += 1
        fig_id = DataVisualizer.figure_counter
        
        # Create figure and plot
        plt.figure(figsize=DEFAULT_FIGURE_SIZE)
        n_values, bin_edges, patches = plt.hist(data, bins=bins, alpha=0.7, edgecolor='black')
        
        # Customize plot
        plt.title(title)
        plt.xlabel('Value')
        plt.ylabel('Frequency')
        plt.grid(True, alpha=0.3)
        
        # Local statistics for annotation
        data_mean = np.mean(data)
        data_std = np.std(data)
        stats_text = f'μ={data_mean:.2f}, σ={data_std:.2f}'
        plt.text(0.02, 0.98, stats_text, transform=plt.gca().transAxes, 
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        # Save if requested
        filename = None
        if save:
            timestamp_str = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.output_dir}/histogram_{fig_id}_{timestamp_str}.png"
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            save_message = f"Saved histogram to {filename}"
            print(save_message)
        
        # Local logging
        plot_duration = datetime.datetime.now() - plot_start
        plot_record = {
            'plot_type': 'histogram',
            'figure_id': fig_id,
            'data_points': len(data),
            'bins': bins,
            'filename': filename,
            'timestamp': plot_start,
            'duration_ms': plot_duration.total_seconds() * 1000
        }
        self.plot_history.append(plot_record)
        
        plt.close()
        return filename or f"histogram_{fig_id}"
    
    def create_scatter_plot(self, x_data: np.ndarray, y_data: np.ndarray, 
                           title: str = "Scatter Plot", save: bool = True) -> str:
        """Create scatter plot with correlation analysis."""
        # Local variables for plotting
        plot_start = datetime.datetime.now()
        DataVisualizer.figure_counter += 1
        fig_id = DataVisualizer.figure_counter
        
        # Validate input data
        if len(x_data) != len(y_data):
            error_message = "x_data and y_data must have same length"
            raise ValueError(error_message)
        
        # Create scatter plot
        plt.figure(figsize=DEFAULT_FIGURE_SIZE)
        scatter_plot = plt.scatter(x_data, y_data, alpha=0.6, s=50)
        
        # Calculate correlation
        correlation: float = np.corrcoef(x_data, y_data)[0, 1]
        
        # Add trend line if correlation is significant
        if abs(correlation) > 0.1:
            trend_coeffs = np.polyfit(x_data, y_data, 1)
            trend_line = np.poly1d(trend_coeffs)
            x_trend = np.linspace(x_data.min(), x_data.max(), 100)
            plt.plot(x_trend, trend_line(x_trend), 'r--', alpha=0.8, linewidth=2)
        
        # Customize plot
        plt.title(title)
        plt.xlabel('X Values')
        plt.ylabel('Y Values')
        plt.grid(True, alpha=0.3)
        
        # Add correlation info
        corr_text = f'Correlation: {correlation:.3f}'
        plt.text(0.02, 0.98, corr_text, transform=plt.gca().transAxes,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
        
        # Save plot
        filename = None
        if save:
            timestamp_str = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.output_dir}/scatter_{fig_id}_{timestamp_str}.png"
            plt.savefig(filename, dpi=300, bbox_inches='tight')
        
        # Local completion logging
        plot_duration = datetime.datetime.now() - plot_start
        plot_record = {
            'plot_type': 'scatter',
            'figure_id': fig_id,
            'data_points': len(x_data),
            'correlation': correlation,
            'filename': filename,
            'timestamp': plot_start,
            'duration_ms': plot_duration.total_seconds() * 1000
        }
        self.plot_history.append(plot_record)
        
        plt.close()
        return filename or f"scatter_{fig_id}"


# Module-level utility functions
def create_sample_dataset(size: int = 1000, features: int = 5) -> Tuple[np.ndarray, np.ndarray]:
    """Create sample dataset for testing."""
    # Local data generation
    np.random.seed(42)  # For reproducibility
    
    # Feature matrix
    X: np.ndarray = np.random.normal(0, 1, (size, features))
    
    # Target with some relationship to features
    noise = np.random.normal(0, 0.1, size)
    y = np.sum(X[:, :2], axis=1) + noise  # Target depends on first two features
    
    return X, y


def benchmark_operations(data_size: int = 10000, iterations: int = 10) -> Dict[str, float]:
    """Benchmark various data operations."""
    # Local benchmarking variables
    benchmark_start = datetime.datetime.now()
    results: Dict[str, float] = {}
    
    # Create test data
    test_data = np.random.random((data_size, data_size // 100))
    
    # Benchmark different operations
    operations = {
        'mean': lambda x: np.mean(x),
        'std': lambda x: np.std(x),
        'sum': lambda x: np.sum(x),
        'max': lambda x: np.max(x),
        'sort': lambda x: np.sort(x.flatten())[:100]  # Sort subset for fairness
    }
    
    for op_name, op_func in operations.items():
        op_times = []
        
        for i in range(iterations):
            start_time = datetime.datetime.now()
            result = op_func(test_data)
            end_time = datetime.datetime.now()
            
            duration = (end_time - start_time).total_seconds() * 1000
            op_times.append(duration)
        
        # Calculate average time
        avg_time = sum(op_times) / len(op_times)
        results[op_name] = avg_time
    
    # Overall benchmark completion
    benchmark_duration = datetime.datetime.now() - benchmark_start
    results['total_benchmark_time'] = benchmark_duration.total_seconds() * 1000
    
    return results