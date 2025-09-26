"""
Hierarchical class inheritance validation for knowledge graph extraction.
This file demonstrates all types of inheritance relationships with click annotations.

Contains:
- 6 classes in inheritance chain: BaseClass -> DerivedClass1 -> ... -> DerivedClass5
- Additional branch: DerivedClass5a inherits from DerivedClass4  
- Each class has __init__ and 2-3 methods
- Mix of global, static, local variables with/without type annotations
- Uses datetime, sys, os modules
"""

import datetime
import sys
import os
from typing import Optional, List, Dict, Any
import click

# Global variables with different patterns
GLOBAL_COUNTER: int = 0
global_debug_mode = True
SYSTEM_START_TIME = datetime.datetime.now()


class BaseClass:
    """Base class demonstrating foundation of hierarchy."""
    
    # Class variables (static)
    class_instances_count: int = 0
    class_creation_time = datetime.datetime.now()
    
    @click.command()
    @click.option('--name', type=str, help='Instance name')
    @click.option('--debug/--no-debug', default=False)
    def __init__(self, name: str = "base", debug: bool = False):
        """Initialize base class with type annotations."""
        global GLOBAL_COUNTER
        GLOBAL_COUNTER += 1
        
        # Instance variables (local to __init__)
        self.instance_id: int = BaseClass.class_instances_count
        self.name = name
        self.created_at = datetime.datetime.now()
        self.debug_enabled: bool = debug
        self.metadata: Dict[str, Any] = {}
        
        BaseClass.class_instances_count += 1
        
        # Local variable without type annotation
        creation_log = f"Created {self.__class__.__name__} instance: {self.name}"
        if global_debug_mode:
            print(creation_log)
    
    def get_info(self) -> Dict[str, Any]:
        """Get instance information with complex variable usage."""
        # Local variables with mixed annotations
        current_time = datetime.datetime.now()
        uptime_seconds: float = (current_time - self.created_at).total_seconds()
        
        # Variable without annotation
        info_dict = {
            'id': self.instance_id,
            'name': self.name,
            'class_name': self.__class__.__name__,
            'uptime_seconds': uptime_seconds,
            'debug_mode': self.debug_enabled
        }
        
        return info_dict
    
    @staticmethod 
    def get_system_info() -> Dict[str, str]:
        """Static method using os and sys modules."""
        # Local variables in static method
        platform_info: str = sys.platform
        current_dir = os.getcwd()
        python_version = sys.version
        
        return {
            'platform': platform_info,
            'current_directory': current_dir, 
            'python_version': python_version
        }


class DerivedClass1(BaseClass):
    """First level derived class."""
    
    # Class variable specific to this level
    derived1_counter = 0
    
    def __init__(self, name: str = "derived1", config: Optional[Dict] = None):
        """Initialize with parent call and additional features."""
        super().__init__(name, debug=True)
        
        # Instance variables with various types
        self.level: int = 1
        self.config = config or {}
        self.children: List[Any] = []
        
        DerivedClass1.derived1_counter += 1
        
        # Local variable 
        initialization_message = f"DerivedClass1 initialized: {self.name}"
        print(initialization_message)
    
    def add_child(self, child_name: str, child_data=None):
        """Add child with mixed parameter annotations."""
        # Local variables with different patterns
        timestamp = datetime.datetime.now()
        child_entry: Dict = {
            'name': child_name,
            'data': child_data,
            'added_at': timestamp
        }
        
        self.children.append(child_entry)
        
        # Local variable without annotation
        log_message = f"Added child: {child_name}"
        if self.debug_enabled:
            print(log_message)
    
    def get_children_count(self) -> int:
        """Simple getter with local variable."""
        count = len(self.children)
        return count


class DerivedClass2(DerivedClass1):
    """Second level derived class."""
    
    # Class variables
    max_depth: int = 10
    processing_queue = []
    
    def __init__(self, name: str = "derived2", max_items: int = 100):
        super().__init__(name)
        
        # Instance variables with annotations
        self.level: int = 2
        self.max_items = max_items
        self.processed_items: List[str] = []
        self.start_time = datetime.datetime.now()
        
        # Local variable usage
        init_data = {'level': self.level, 'max_items': max_items}
        self.metadata.update(init_data)
    
    def process_item(self, item: str, priority: int = 1):
        """Process an item with priority."""
        # Local variables mixed annotations
        processing_time = datetime.datetime.now()
        item_info: Dict = {
            'item': item,
            'priority': priority,
            'processed_at': processing_time
        }
        
        self.processed_items.append(item)
        
        # Local computation
        total_processed = len(self.processed_items)
        if total_processed > self.max_items:
            overflow_message = f"Warning: Exceeded max items ({self.max_items})"
            print(overflow_message)
    
    @classmethod
    def get_queue_status(cls) -> Dict[str, int]:
        """Class method accessing class variables."""
        queue_length = len(cls.processing_queue)
        status_info = {
            'queue_length': queue_length,
            'max_depth': cls.max_depth
        }
        return status_info


class DerivedClass3(DerivedClass2):
    """Third level derived class with more complexity."""
    
    validation_rules: Dict[str, Any] = {}
    
    def __init__(self, name: str = "derived3", validation_enabled: bool = True):
        super().__init__(name, max_items=50)
        
        self.level = 3
        self.validation_enabled: bool = validation_enabled
        self.errors: List[str] = []
        self.warnings = []  # No type annotation
        
        # Local setup
        setup_time = datetime.datetime.now()
        self.metadata['setup_time'] = setup_time
    
    def validate_data(self, data: Any, rules: Optional[Dict] = None) -> bool:
        """Validate data against rules."""
        # Local variables with mixed patterns
        validation_start: datetime.datetime = datetime.datetime.now()
        is_valid = True
        error_messages = []
        
        if not self.validation_enabled:
            skip_message = "Validation disabled"
            print(skip_message)
            return True
        
        # Simple validation logic
        if data is None:
            error_msg = "Data cannot be None"
            self.errors.append(error_msg)
            is_valid = False
        
        # Local computation without annotation
        validation_duration = datetime.datetime.now() - validation_start
        print(f"Validation took: {validation_duration.total_seconds()} seconds")
        
        return is_valid


class DerivedClass4(DerivedClass3):
    """Fourth level derived class."""
    
    performance_metrics = {}
    cache_enabled: bool = True
    
    def __init__(self, name: str = "derived4", cache_size: int = 1000):
        super().__init__(name)
        
        self.level = 4  
        self.cache_size: int = cache_size
        self.cache: Dict[str, Any] = {}
        self.hit_count = 0
        self.miss_count = 0
        
        # Local initialization
        cache_info = f"Cache initialized with size: {cache_size}"
        print(cache_info)
    
    def get_cached_value(self, key: str, default_value=None):
        """Get value from cache with statistics."""
        # Local variables
        lookup_time = datetime.datetime.now()
        
        if key in self.cache:
            self.hit_count += 1
            cached_value = self.cache[key]
            hit_message = f"Cache hit for key: {key}"
            print(hit_message)
            return cached_value
        else:
            self.miss_count += 1
            miss_message = f"Cache miss for key: {key}"
            print(miss_message)
            return default_value
    
    def get_cache_statistics(self) -> Dict[str, float]:
        """Calculate cache performance metrics."""
        total_requests = self.hit_count + self.miss_count
        
        if total_requests == 0:
            hit_ratio = 0.0
        else:
            hit_ratio: float = self.hit_count / total_requests
        
        # Local metrics calculation
        stats = {
            'hit_ratio': hit_ratio,
            'total_requests': total_requests,
            'cache_size': len(self.cache)
        }
        
        return stats


class DerivedClass5(DerivedClass4):
    """Fifth level derived class - deepest in main chain."""
    
    optimization_level: int = 3
    
    def __init__(self, name: str = "derived5", auto_optimize: bool = True):
        super().__init__(name, cache_size=2000)
        
        self.level = 5
        self.auto_optimize: bool = auto_optimize  
        self.optimization_history: List[Dict] = []
        
        # Local setup with OS interaction
        current_pid = os.getpid()
        process_info = {
            'pid': current_pid,
            'started_at': datetime.datetime.now()
        }
        self.metadata['process_info'] = process_info
    
    def optimize_performance(self, target_metric: str = "speed"):
        """Perform optimization with detailed logging."""
        # Local variables with rich typing
        optimization_start: datetime.datetime = datetime.datetime.now()
        previous_metrics = self.get_cache_statistics()
        
        if self.auto_optimize:
            # Simulate optimization
            optimization_actions = ['cache_cleanup', 'memory_compact', 'index_rebuild']
            
            for action in optimization_actions:
                action_start = datetime.datetime.now()
                # Simulate action (in real code, would do actual work)
                action_duration = datetime.datetime.now() - action_start
                
                # Local log entry without annotation
                log_entry = {
                    'action': action,
                    'duration_ms': action_duration.total_seconds() * 1000,
                    'timestamp': action_start
                }
                self.optimization_history.append(log_entry)
        
        # Final metrics
        final_duration = datetime.datetime.now() - optimization_start
        summary_message = f"Optimization completed in {final_duration.total_seconds()} seconds"
        print(summary_message)


class DerivedClass5a(DerivedClass4):
    """Alternative branch from DerivedClass4 - demonstrates branching inheritance."""
    
    experimental_features: bool = True
    
    def __init__(self, name: str = "derived5a", feature_flags: Optional[List[str]] = None):
        super().__init__(name, cache_size=500)
        
        self.level = 5  # Same level as DerivedClass5 but different branch
        self.feature_flags: List[str] = feature_flags or []
        self.experimental_data: Dict = {}
        
        # Local setup
        branch_info = "Initialized experimental branch"
        print(branch_info)
        
        # Feature flag processing
        if self.feature_flags:
            for flag in self.feature_flags:
                flag_entry = {
                    'flag': flag,
                    'enabled_at': datetime.datetime.now(),
                    'status': 'active'
                }
                self.experimental_data[flag] = flag_entry
    
    def run_experiment(self, experiment_name: str, parameters: Dict = None):
        """Run experimental feature with parameter variations."""
        # Local setup variables
        experiment_start = datetime.datetime.now()
        param_dict = parameters or {}
        
        # Check if feature is enabled
        is_enabled: bool = experiment_name in self.feature_flags
        
        if not is_enabled:
            disabled_message = f"Experiment {experiment_name} is not enabled"
            print(disabled_message)
            return None
        
        # Run experiment simulation
        result_data = {
            'name': experiment_name,
            'parameters': param_dict,
            'started_at': experiment_start,
            'status': 'completed'
        }
        
        # Local result processing
        experiment_duration = datetime.datetime.now() - experiment_start
        result_data['duration_ms'] = experiment_duration.total_seconds() * 1000
        
        completion_message = f"Experiment {experiment_name} completed"
        print(completion_message)
        
        return result_data


# Module-level function for additional CALLS relationships
def create_hierarchy_instance(class_name: str, instance_name: str = "test"):
    """Factory function to create instances of different hierarchy classes."""
    # Local mapping without type annotation
    class_map = {
        'base': BaseClass,
        'derived1': DerivedClass1,
        'derived2': DerivedClass2, 
        'derived3': DerivedClass3,
        'derived4': DerivedClass4,
        'derived5': DerivedClass5,
        'derived5a': DerivedClass5a
    }
    
    if class_name in class_map:
        selected_class = class_map[class_name]
        # This creates an INSTANTIATES relationship
        instance = selected_class(instance_name)
        return instance
    else:
        error_message = f"Unknown class: {class_name}"
        raise ValueError(error_message)


def print_global_statistics():
    """Print global statistics using module-level variables."""
    # Local variables in module function
    current_time = datetime.datetime.now()
    uptime: datetime.timedelta = current_time - SYSTEM_START_TIME
    
    print(f"Global counter: {GLOBAL_COUNTER}")
    print(f"System uptime: {uptime.total_seconds()} seconds")
    print(f"Base class instances: {BaseClass.class_instances_count}")
    print(f"Debug mode: {global_debug_mode}")