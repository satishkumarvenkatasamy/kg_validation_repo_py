"""
Orchestrator for knowledge graph validation repository.
This file instantiates and coordinates all classes from other modules,
demonstrating INSTANTIATES and CALLS relationships for validation.

Contains:
- Comprehensive instantiation of all hierarchy classes  
- Data processing workflow orchestration
- Visualization pipeline coordination
- Cross-module method calls and interactions
"""

import datetime
import sys
import os
from typing import List, Dict, Any, Optional, Tuple

# Import all classes for INSTANTIATES relationships
from hierarchy_classes import (
    BaseClass, DerivedClass1, DerivedClass2, DerivedClass3, 
    DerivedClass4, DerivedClass5, DerivedClass5a,
    create_hierarchy_instance, print_global_statistics
)

from data_processing import (
    DataProcessor, DataFrameManager, DataVisualizer,
    create_sample_dataset, benchmark_operations
)

# Global orchestration variables
ORCHESTRATION_START_TIME: datetime.datetime = datetime.datetime.now()
active_instances: Dict[str, Any] = {}
operation_log: List[Dict] = []


class ValidationOrchestrator:
    """Main orchestrator class that manages the entire validation workflow."""
    
    # Class configuration
    max_instances: int = 50
    default_test_size: int = 1000
    
    def __init__(self, name: str = "kg_validator", verbose: bool = True):
        """Initialize the orchestrator with all necessary components."""
        self.name = name
        self.verbose: bool = verbose
        self.created_at = datetime.datetime.now()
        self.instance_registry: Dict[str, Any] = {}
        self.test_results: Dict[str, Any] = {}
        
        # Local setup variables
        setup_message = f"ValidationOrchestrator '{name}' initializing..."
        if self.verbose:
            print(setup_message)
        
        # Initialize core components - INSTANTIATES relationships
        self._setup_hierarchy_instances()
        self._setup_data_processing_instances()
        self._setup_visualization_instances()
        
        initialization_time = datetime.datetime.now() - self.created_at
        completion_message = f"Orchestrator setup completed in {initialization_time.total_seconds():.3f} seconds"
        if self.verbose:
            print(completion_message)
    
    def _setup_hierarchy_instances(self):
        """Set up instances of all hierarchy classes - demonstrates multiple INSTANTIATES."""
        # Local setup variables
        setup_start = datetime.datetime.now()
        hierarchy_instances: Dict[str, Any] = {}
        
        # INSTANTIATES BaseClass
        base_instance = BaseClass("base_orchestrator", debug=True)
        hierarchy_instances['base'] = base_instance
        self.instance_registry['base_class'] = base_instance
        
        # INSTANTIATES DerivedClass1
        derived1_instance = DerivedClass1("derived1_orchestrator", {'mode': 'test'})
        hierarchy_instances['derived1'] = derived1_instance
        self.instance_registry['derived_class_1'] = derived1_instance
        
        # INSTANTIATES DerivedClass2 
        derived2_instance = DerivedClass2("derived2_orchestrator", max_items=200)
        hierarchy_instances['derived2'] = derived2_instance
        self.instance_registry['derived_class_2'] = derived2_instance
        
        # INSTANTIATES DerivedClass3
        derived3_instance = DerivedClass3("derived3_orchestrator", validation_enabled=True)
        hierarchy_instances['derived3'] = derived3_instance
        self.instance_registry['derived_class_3'] = derived3_instance
        
        # INSTANTIATES DerivedClass4
        derived4_instance = DerivedClass4("derived4_orchestrator", cache_size=5000)
        hierarchy_instances['derived4'] = derived4_instance
        self.instance_registry['derived_class_4'] = derived4_instance
        
        # INSTANTIATES DerivedClass5 (main branch)
        derived5_instance = DerivedClass5("derived5_orchestrator", auto_optimize=True)
        hierarchy_instances['derived5'] = derived5_instance
        self.instance_registry['derived_class_5'] = derived5_instance
        
        # INSTANTIATES DerivedClass5a (alternative branch)
        derived5a_instance = DerivedClass5a("derived5a_orchestrator", ['experiment_a', 'experiment_b'])
        hierarchy_instances['derived5a'] = derived5a_instance
        self.instance_registry['derived_class_5a'] = derived5a_instance
        
        # Store in global registry
        active_instances.update(hierarchy_instances)
        
        # Local completion logging
        setup_duration = datetime.datetime.now() - setup_start
        if self.verbose:
            hierarchy_count = len(hierarchy_instances)
            setup_message = f"Created {hierarchy_count} hierarchy instances in {setup_duration.total_seconds():.3f}s"
            print(setup_message)
    
    def _setup_data_processing_instances(self):
        """Set up data processing components - more INSTANTIATES relationships."""
        # Local variables for setup
        setup_start = datetime.datetime.now()
        processing_instances: Dict[str, Any] = {}
        
        # INSTANTIATES DataProcessor with different configurations
        primary_processor = DataProcessor("primary_processor", precision="double")
        processing_instances['primary_processor'] = primary_processor
        self.instance_registry['data_processor'] = primary_processor
        
        # INSTANTIATES secondary DataProcessor
        secondary_processor = DataProcessor("secondary_processor", precision="single")
        processing_instances['secondary_processor'] = secondary_processor
        self.instance_registry['data_processor_2'] = secondary_processor
        
        # INSTANTIATES DataFrameManager
        df_manager = DataFrameManager("orchestrator_df_manager", auto_optimize=True)
        processing_instances['df_manager'] = df_manager
        self.instance_registry['dataframe_manager'] = df_manager
        
        # Store in global registry
        active_instances.update(processing_instances)
        
        # Local completion logging
        setup_duration = datetime.datetime.now() - setup_start
        if self.verbose:
            processing_count = len(processing_instances)
            setup_message = f"Created {processing_count} data processing instances"
            print(setup_message)
    
    def _setup_visualization_instances(self):
        """Set up visualization components - final INSTANTIATES relationships."""
        # Local setup variables
        setup_start = datetime.datetime.now()
        
        # Create output directory for plots
        plots_dir = "validation_plots"
        
        # INSTANTIATES DataVisualizer
        primary_visualizer = DataVisualizer("primary_viz", plots_dir)
        self.instance_registry['visualizer'] = primary_visualizer
        active_instances['visualizer'] = primary_visualizer
        
        # Local completion
        setup_duration = datetime.datetime.now() - setup_start
        if self.verbose:
            viz_message = f"Created visualization instance with output dir: {plots_dir}"
            print(viz_message)
    
    def run_hierarchy_tests(self) -> Dict[str, Any]:
        """Execute tests on hierarchy classes - demonstrates CALLS relationships."""
        # Local test variables
        test_start = datetime.datetime.now()
        test_results: Dict[str, Any] = {}
        
        if self.verbose:
            print("Running hierarchy class tests...")
        
        # Test BaseClass - CALLS base class methods
        base_instance = self.instance_registry['base_class']
        base_info = base_instance.get_info()  # CALLS get_info method
        system_info = BaseClass.get_system_info()  # CALLS static method
        test_results['base_class'] = {
            'instance_info': base_info,
            'system_info': system_info
        }
        
        # Test DerivedClass1 - CALLS derived class methods
        derived1_instance = self.instance_registry['derived_class_1']
        derived1_instance.add_child("test_child_1", {"type": "test"})  # CALLS add_child
        derived1_instance.add_child("test_child_2", {"type": "validation"})  # CALLS add_child
        children_count = derived1_instance.get_children_count()  # CALLS get_children_count
        test_results['derived_class_1'] = {
            'children_count': children_count,
            'instance_info': derived1_instance.get_info()  # CALLS inherited method
        }
        
        # Test DerivedClass2 - CALLS class and instance methods
        derived2_instance = self.instance_registry['derived_class_2']
        derived2_instance.process_item("item_1", priority=1)  # CALLS process_item
        derived2_instance.process_item("item_2", priority=2)  # CALLS process_item
        derived2_instance.process_item("item_3")  # CALLS with default parameter
        queue_status = DerivedClass2.get_queue_status()  # CALLS class method
        test_results['derived_class_2'] = {
            'queue_status': queue_status,
            'processed_items': len(derived2_instance.processed_items)
        }
        
        # Test DerivedClass3 - CALLS validation methods
        derived3_instance = self.instance_registry['derived_class_3']
        validation_result1 = derived3_instance.validate_data([1, 2, 3])  # CALLS validate_data
        validation_result2 = derived3_instance.validate_data(None)  # CALLS with invalid data
        test_results['derived_class_3'] = {
            'validation_results': [validation_result1, validation_result2],
            'error_count': len(derived3_instance.errors)
        }
        
        # Test DerivedClass4 - CALLS cache methods
        derived4_instance = self.instance_registry['derived_class_4']
        # Populate cache
        cached_value1 = derived4_instance.get_cached_value("key1", "default1")  # CALLS get_cached_value (miss)
        derived4_instance.cache["key1"] = "cached_value_1"  # Direct cache assignment
        cached_value2 = derived4_instance.get_cached_value("key1", "default1")  # CALLS get_cached_value (hit)
        cache_stats = derived4_instance.get_cache_statistics()  # CALLS get_cache_statistics
        test_results['derived_class_4'] = {
            'cache_stats': cache_stats,
            'cached_values': [cached_value1, cached_value2]
        }
        
        # Test DerivedClass5 - CALLS optimization methods
        derived5_instance = self.instance_registry['derived_class_5']
        derived5_instance.optimize_performance("speed")  # CALLS optimize_performance
        optimization_history = len(derived5_instance.optimization_history)
        test_results['derived_class_5'] = {
            'optimization_history_count': optimization_history,
            'instance_info': derived5_instance.get_info()  # CALLS inherited method
        }
        
        # Test DerivedClass5a - CALLS experimental methods
        derived5a_instance = self.instance_registry['derived_class_5a']
        experiment_result1 = derived5a_instance.run_experiment("experiment_a", {'param1': 10})  # CALLS run_experiment
        experiment_result2 = derived5a_instance.run_experiment("experiment_c", {'param2': 20})  # CALLS (disabled experiment)
        test_results['derived_class_5a'] = {
            'experiment_results': [experiment_result1, experiment_result2],
            'experimental_data_count': len(derived5a_instance.experimental_data)
        }
        
        # Test factory function - CALLS module-level function
        factory_instance = create_hierarchy_instance("derived2", "factory_test")  # CALLS factory function
        factory_info = factory_instance.get_info()  # CALLS method on factory-created instance
        test_results['factory_test'] = {
            'factory_instance_info': factory_info,
            'factory_class': factory_instance.__class__.__name__
        }
        
        # Local test completion
        test_duration = datetime.datetime.now() - test_start
        test_results['test_metadata'] = {
            'duration_seconds': test_duration.total_seconds(),
            'tests_completed': len(test_results) - 1  # Excluding metadata itself
        }
        
        if self.verbose:
            completion_message = f"Hierarchy tests completed in {test_duration.total_seconds():.3f} seconds"
            print(completion_message)
        
        return test_results
    
    def run_data_processing_tests(self) -> Dict[str, Any]:
        """Execute data processing tests - more CALLS relationships."""
        # Local test setup
        test_start = datetime.datetime.now()
        test_results: Dict[str, Any] = {}
        
        if self.verbose:
            print("Running data processing tests...")
        
        # Test primary DataProcessor - CALLS DataProcessor methods
        primary_processor = self.instance_registry['data_processor']
        
        # Create and process test data
        test_array = primary_processor.create_random_data((100, 10), seed=42)  # CALLS create_random_data
        stats = primary_processor.compute_statistics(test_array)  # CALLS compute_statistics
        normalized_array = primary_processor.apply_transformation(test_array, "normalize")  # CALLS apply_transformation
        log_transformed = primary_processor.apply_transformation(test_array, "log")  # CALLS with different parameter
        
        test_results['primary_processor'] = {
            'original_stats': stats,
            'normalized_shape': normalized_array.shape,
            'log_transformed_shape': log_transformed.shape,
            'operation_count': primary_processor.operation_count,
            'cache_size': len(primary_processor.data_cache)
        }
        
        # Test secondary processor with different precision
        secondary_processor = self.instance_registry['data_processor_2']
        small_array = secondary_processor.create_random_data((50, 5))  # CALLS with different parameters
        small_stats = secondary_processor.compute_statistics(small_array)  # CALLS compute_statistics
        
        test_results['secondary_processor'] = {
            'small_array_stats': small_stats,
            'precision': secondary_processor.precision,
            'dtype': str(secondary_processor.dtype)
        }
        
        # Test DataFrameManager - CALLS DataFrame methods
        df_manager = self.instance_registry['dataframe_manager']
        
        # Create and analyze sample DataFrame
        sample_df = df_manager.create_sample_dataframe(rows=200, columns=['feature1', 'feature2', 'target'])  # CALLS create_sample_dataframe
        df_analysis = df_manager.analyze_dataframe(sample_df, include_plots=False)  # CALLS analyze_dataframe
        
        # Apply filters and transformations
        filters = {'feature1': {'operator': '>', 'value': 0}}
        transformations = {'feature2': 'normalize'}
        filtered_df = df_manager.filter_and_transform(sample_df, filters, transformations)  # CALLS filter_and_transform
        
        test_results['dataframe_manager'] = {
            'original_shape': sample_df.shape,
            'filtered_shape': filtered_df.shape,
            'analysis_summary': {
                'memory_usage': df_analysis['memory_usage_bytes'],
                'numeric_columns': len(df_analysis['numeric_columns']),
                'missing_values_total': sum(df_analysis['missing_values'].values())
            },
            'operation_log_count': len(df_manager.operation_log)
        }
        
        # Test module-level functions - CALLS module functions
        sample_X, sample_y = create_sample_dataset(size=500, features=3)  # CALLS create_sample_dataset
        benchmark_results = benchmark_operations(data_size=1000, iterations=5)  # CALLS benchmark_operations
        
        test_results['module_functions'] = {
            'sample_dataset_shape': (sample_X.shape, sample_y.shape),
            'benchmark_results': benchmark_results
        }
        
        # Local test completion
        test_duration = datetime.datetime.now() - test_start
        test_results['test_metadata'] = {
            'duration_seconds': test_duration.total_seconds(),
            'data_points_processed': test_array.size + small_array.size + sample_df.size
        }
        
        if self.verbose:
            completion_message = f"Data processing tests completed in {test_duration.total_seconds():.3f} seconds"
            print(completion_message)
        
        return test_results
    
    def run_visualization_tests(self) -> Dict[str, Any]:
        """Execute visualization tests - CALLS visualization methods."""
        # Local test variables
        test_start = datetime.datetime.now()
        test_results: Dict[str, Any] = {}
        
        if self.verbose:
            print("Running visualization tests...")
        
        # Get visualizer instance
        visualizer = self.instance_registry['visualizer']
        
        # Get sample data from data processor
        data_processor = self.instance_registry['data_processor']
        histogram_data = data_processor.create_random_data((1000,), seed=123)  # CALLS create_random_data
        
        # Create histogram - CALLS DataVisualizer methods
        hist_filename = visualizer.create_histogram(histogram_data, "Validation Histogram", bins=25, save=True)  # CALLS create_histogram
        
        # Create scatter plot data
        scatter_x = data_processor.create_random_data((500,), seed=456)  # CALLS create_random_data
        scatter_y = scatter_x * 2 + data_processor.create_random_data((500,), seed=789)  # CALLS again
        
        # Create scatter plot - CALLS create_scatter_plot
        scatter_filename = visualizer.create_scatter_plot(scatter_x, scatter_y, "Validation Scatter Plot", save=True)  # CALLS create_scatter_plot
        
        test_results['visualization'] = {
            'histogram_filename': hist_filename,
            'scatter_filename': scatter_filename,
            'plot_history_count': len(visualizer.plot_history),
            'figures_created': len([p for p in visualizer.plot_history if p.get('filename')])
        }
        
        # Local test completion
        test_duration = datetime.datetime.now() - test_start
        test_results['test_metadata'] = {
            'duration_seconds': test_duration.total_seconds(),
            'plots_created': 2
        }
        
        if self.verbose:
            completion_message = f"Visualization tests completed in {test_duration.total_seconds():.3f} seconds"
            print(completion_message)
        
        return test_results
    
    def run_integration_tests(self) -> Dict[str, Any]:
        """Execute integration tests combining all components."""
        # Local integration setup
        test_start = datetime.datetime.now()
        integration_results: Dict[str, Any] = {}
        
        if self.verbose:
            print("Running integration tests...")
        
        # Integration test: Use hierarchy instances with data processing
        derived4_instance = self.instance_registry['derived_class_4']
        data_processor = self.instance_registry['data_processor']
        
        # Generate data using data processor
        integration_data = data_processor.create_random_data((200, 5))  # CALLS create_random_data
        data_stats = data_processor.compute_statistics(integration_data)  # CALLS compute_statistics
        
        # Cache the statistics in hierarchy instance
        cache_key = "integration_stats"
        derived4_instance.cache[cache_key] = data_stats
        
        # Retrieve and validate cached data
        retrieved_stats = derived4_instance.get_cached_value(cache_key)  # CALLS get_cached_value
        cache_performance = derived4_instance.get_cache_statistics()  # CALLS get_cache_statistics
        
        # Integration test: DataFrame with visualization
        df_manager = self.instance_registry['dataframe_manager']
        visualizer = self.instance_registry['visualizer']
        
        # Create DataFrame with integration data
        columns = ['x', 'y', 'z', 'w', 'target']
        integration_df = df_manager.create_sample_dataframe(150, columns)  # CALLS create_sample_dataframe
        df_analysis = df_manager.analyze_dataframe(integration_df)  # CALLS analyze_dataframe
        
        # Extract numeric data for visualization
        numeric_data = integration_df['x'].values
        target_data = integration_df['target'].values
        
        # Create integrated visualization
        integrated_plot = visualizer.create_scatter_plot(numeric_data, range(len(numeric_data)), 
                                                       "Integration Test Plot")  # CALLS create_scatter_plot
        
        # Call module-level function from hierarchy_classes
        print_global_statistics()  # CALLS module function
        
        # Compile integration results
        integration_results = {
            'cache_integration': {
                'cache_hit': retrieved_stats is not None,
                'cache_performance': cache_performance,
                'data_shape': integration_data.shape
            },
            'dataframe_visualization_integration': {
                'df_shape': integration_df.shape,
                'plot_created': integrated_plot is not None,
                'analysis_columns': len(df_analysis['columns'])
            },
            'cross_module_calls': {
                'hierarchy_to_processing': True,
                'processing_to_visualization': True,
                'module_function_calls': True
            }
        }
        
        # Local integration completion
        test_duration = datetime.datetime.now() - test_start
        integration_results['test_metadata'] = {
            'duration_seconds': test_duration.total_seconds(),
            'components_integrated': 4  # hierarchy, processing, visualization, module functions
        }
        
        if self.verbose:
            completion_message = f"Integration tests completed in {test_duration.total_seconds():.3f} seconds"
            print(completion_message)
        
        return integration_results
    
    def generate_validation_report(self) -> Dict[str, Any]:
        """Generate comprehensive validation report."""
        # Local report generation
        report_start = datetime.datetime.now()
        
        if self.verbose:
            print("Generating validation report...")
        
        # Run all test suites - CALLS all test methods
        hierarchy_results = self.run_hierarchy_tests()  # CALLS run_hierarchy_tests
        processing_results = self.run_data_processing_tests()  # CALLS run_data_processing_tests  
        visualization_results = self.run_visualization_tests()  # CALLS run_visualization_tests
        integration_results = self.run_integration_tests()  # CALLS run_integration_tests
        
        # Compile comprehensive report
        validation_report = {
            'orchestrator_info': {
                'name': self.name,
                'created_at': self.created_at.isoformat(),
                'instance_count': len(self.instance_registry),
                'verbose_mode': self.verbose
            },
            'test_results': {
                'hierarchy_tests': hierarchy_results,
                'data_processing_tests': processing_results,
                'visualization_tests': visualization_results,
                'integration_tests': integration_results
            },
            'instance_registry': {
                'registered_instances': list(self.instance_registry.keys()),
                'total_instances': len(self.instance_registry),
                'active_global_instances': len(active_instances)
            },
            'system_info': {
                'python_version': sys.version,
                'platform': sys.platform,
                'current_directory': os.getcwd(),
                'orchestration_start': ORCHESTRATION_START_TIME.isoformat()
            }
        }
        
        # Local report finalization
        report_duration = datetime.datetime.now() - report_start
        validation_report['report_metadata'] = {
            'generation_duration_seconds': report_duration.total_seconds(),
            'total_tests_run': 4,
            'report_generated_at': datetime.datetime.now().isoformat()
        }
        
        # Store results for later access
        self.test_results = validation_report
        
        if self.verbose:
            completion_message = f"Validation report generated in {report_duration.total_seconds():.3f} seconds"
            print(completion_message)
            print(f"Total instances created: {len(self.instance_registry)}")
            print(f"Global instances active: {len(active_instances)}")
        
        return validation_report


def main():
    """Main function demonstrating complete workflow - INSTANTIATES and CALLS everything."""
    # Local main function variables
    main_start = datetime.datetime.now()
    
    print("=" * 60)
    print("Knowledge Graph Validation Repository - Python")
    print("=" * 60)
    
    # INSTANTIATES the main orchestrator
    orchestrator = ValidationOrchestrator("kg_validation_orchestrator", verbose=True)
    
    # CALLS the comprehensive validation workflow
    validation_report = orchestrator.generate_validation_report()
    
    # Print summary results
    print("\nValidation Summary:")
    print("-" * 40)
    
    instance_count = validation_report['orchestrator_info']['instance_count']
    print(f"Instances Created: {instance_count}")
    
    test_results = validation_report['test_results']
    for test_name, results in test_results.items():
        if 'test_metadata' in results:
            duration = results['test_metadata']['duration_seconds']
            print(f"{test_name}: {duration:.3f}s")
    
    # Total execution time
    main_duration = datetime.datetime.now() - main_start
    print(f"\nTotal Execution Time: {main_duration.total_seconds():.3f} seconds")
    
    # CALLS module-level function for final statistics
    print("\nFinal Global Statistics:")
    print_global_statistics()
    
    print("\n" + "=" * 60)
    print("Validation Complete - Knowledge Graph Ready for Testing")
    print("=" * 60)
    
    return validation_report


if __name__ == "__main__":
    # Execute main workflow - this creates all INSTANTIATES and CALLS relationships
    report = main()