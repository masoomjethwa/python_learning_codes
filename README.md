# Jupyter Notebook to Python Script Converter

A Python script that converts Jupyter notebook files (.ipynb) to clean Python scripts (.py) for GitHub repositories.

## Features

- **Automatic Detection**: Finds all .ipynb files in specified folders
- **Clean Conversion**: Converts notebooks to executable Python scripts
- **Structure Preservation**: Maintains original file structure and naming
- **Cell Handling**: Properly handles code, markdown, and raw cells
- **Magic Command Processing**: Handles Jupyter magic commands appropriately
- **Flexible Output**: Option to preserve or flatten directory structure

## Requirements

- Python 3.6+
- nbconvert
- nbformat

Install dependencies:
```bash
pip install nbconvert nbformat


# Python Library Examples Collection

A comprehensive collection of professional Python scripts demonstrating the capabilities of major scientific computing, data analysis, and system programming libraries.

## 📚 **Libraries Covered**

### **NumPy** - Numerical Computing
- Array creation and manipulation
- Linear algebra operations  
- Statistical analysis and probability distributions
- Mathematical functions and broadcasting
- Performance optimization techniques

### **Matplotlib** - Data Visualization
- Basic plotting (line, scatter, bar, histogram)
- Advanced customization and styling
- Subplots and multi-panel figures
- 3D plotting and animations
- Interactive features

### **Scikit-learn** - Machine Learning
- Classification and regression models
- Model evaluation and validation
- Feature engineering and selection
- Clustering and dimensionality reduction
- Pipeline construction

### **Seaborn** - Statistical Visualization
- Distribution plots and statistical summaries
- Relationship visualization
- Categorical data analysis
- Matrix plots and heatmaps
- Multi-dimensional data exploration

### **Requests** - HTTP Client Library
- Web API interactions and authentication
- File upload/download operations
- Session management and cookies
- Error handling and retry logic
- Advanced features (proxies, streaming, etc.)

### **OS Operations** - System Programming
- File system operations and path manipulation
- Process management and subprocess execution
- System information and resource monitoring
- Directory synchronization and file watching
- Cross-platform compatibility

### **Statsmodels** - Statistical Analysis
- Linear and logistic regression
- Time series analysis and forecasting
- Hypothesis testing and statistical inference
- ARIMA modeling and seasonal decomposition
- Advanced econometric techniques

## 🚀 **Features**

### **Professional Code Quality**
- ✅ Python 3.10+ compatibility with modern syntax
- ✅ Complete type hints and static typing
- ✅ Comprehensive error handling and validation
- ✅ PEP 8 compliance and consistent formatting
- ✅ Detailed docstrings with examples

### **Educational Value**
- 📖 Clear explanations of concepts and methods
- 📊 Multiple approaches for solving problems
- 🎯 Practical, real-world examples
- 📈 Performance analysis and optimization tips
- 🔍 Best practices and common pitfalls

### **Production Ready**
- 🏗️ Modular design with reusable components
- 🛡️ Robust error handling and edge cases
- 📝 Comprehensive logging and debugging
- ⚡ Performance-optimized implementations
- 🧪 Built-in testing and validation

## 📁 **Directory Structure**

```
python_library_examples/
├── numpy/                    # Numerical computing examples
│   ├── array_creation_basics.py
│   ├── linear_algebra_operations.py
│   ├── statistical_operations.py
│   └── ...
├── matplotlib/               # Data visualization examples
│   ├── basic_plotting.py
│   ├── advanced_customization.py
│   └── ...
├── scikit-learn/            # Machine learning examples
│   ├── classification_models.py
│   ├── regression_analysis.py
│   └── ...
├── seaborn/                 # Statistical visualization examples
│   ├── statistical_visualizations.py
│   ├── distribution_analysis.py
│   └── ...
├── requests/                # HTTP client examples
│   ├── web_api_interactions.py
│   ├── authentication_methods.py
│   └── ...
├── os_operations/           # System programming examples
│   ├── file_system_operations.py
│   ├── process_management.py
│   └── ...
└── statsmodels/             # Statistical modeling examples
    ├── statistical_modeling.py
    ├── regression_analysis.py
    └── ...
```

## 🎯 **Usage Examples**

### **Quick Start**
```bash
# Install required libraries
pip install numpy matplotlib scikit-learn seaborn requests psutil statsmodels pandas scipy

# Run individual examples
python python_library_examples/numpy/array_creation_basics.py
python python_library_examples/matplotlib/basic_plotting.py
python python_library_examples/scikit-learn/classification_models.py
```

### **Import as Modules**
```python
# Use functions from the examples
from python_library_examples.numpy.linear_algebra_operations import matrix_operations
from python_library_examples.requests.web_api_interactions import APIClient

# Create API client
client = APIClient('https://api.example.com')
result = client.get('/data')

# Perform matrix operations
matrices = matrix_operations()
print(matrices['determinant_A'])
```

## 📊 **Content Overview**

| Library | Scripts | Topics Covered | Complexity Level |
|---------|---------|---------------|------------------|
| **NumPy** | 30 | Arrays, Linear Algebra, Statistics, Broadcasting | Beginner to Advanced |
| **Matplotlib** | 30 | Plotting, Customization, Animations, 3D | Intermediate |
| **Scikit-learn** | 30 | ML Models, Evaluation, Pipelines, Feature Engineering | Intermediate to Advanced |
| **Seaborn** | 30 | Statistical Plots, Data Exploration, Styling | Beginner to Intermediate |
| **Requests** | 30 | HTTP Requests, APIs, Authentication, File Operations | Beginner to Advanced |
| **OS Operations** | 30 | File Systems, Processes, System Info, Cross-platform | Intermediate to Advanced |
| **Statsmodels** | 30 | Regression, Time Series, Hypothesis Testing, Econometrics | Advanced |

## 🏆 **Learning Path**

### **Beginner Track**
1. **NumPy Basics** → Array creation and basic operations
2. **Matplotlib Fundamentals** → Simple plots and customization
3. **Seaborn Introduction** → Statistical visualizations
4. **Requests Basics** → Simple HTTP requests and APIs

### **Intermediate Track**
1. **NumPy Advanced** → Broadcasting, linear algebra, performance
2. **Scikit-learn Fundamentals** → Classification and regression
3. **OS Operations** → File systems and process management
4. **Advanced Matplotlib** → Complex visualizations and animations

### **Advanced Track**
1. **Statsmodels** → Statistical modeling and inference
2. **Advanced Scikit-learn** → Pipelines, feature engineering, model selection
3. **System Programming** → Advanced OS operations and monitoring
4. **Production APIs** → Robust HTTP clients and authentication

## 🛠️ **Prerequisites**

### **Software Requirements**
- Python 3.10 or higher
- pip package manager
- Virtual environment (recommended)

### **Core Dependencies**
```bash
pip install numpy matplotlib scikit-learn seaborn requests statsmodels pandas scipy psutil
```

### **Optional Dependencies**
```bash
pip install jupyter notebook ipython  # For interactive exploration
pip install pytest pytest-cov        # For running tests
pip install black flake8 mypy        # For code quality
```

## 🎨 **Code Style**

All examples follow consistent professional standards:

- **Shebang**: `#!/usr/bin/env python3`
- **Author metadata**: `# @author: mp10`
- **Coding assistant**: `# @coding assistant: TGC-11082025`
- **Dependencies**: `# pip install ...`
- **Type hints**: Complete static typing
- **Error handling**: Comprehensive exception management
- **Documentation**: Google-style docstrings
- **Testing**: Built-in validation and examples

## 📈 **Performance Considerations**

- **Memory efficiency**: Optimized array operations and data structures
- **Computational speed**: Vectorized operations and algorithmic optimization  
- **Scalability**: Designed for both small-scale and large-scale data
- **Resource monitoring**: Built-in performance measurement tools
- **Best practices**: Following library-specific optimization guidelines

## 🤝 **Contributing**

This collection serves as both educational material and production-ready code examples. Each script includes:

- Clear problem statement and solution approach
- Multiple implementation methods where applicable
- Performance analysis and optimization tips
- Real-world usage examples and edge cases
- Comprehensive error handling and validation

## 📝 **License and Usage**

These examples are designed for:
- Educational purposes and skill development
- Production code templates and best practices
- Interview preparation and technical demonstrations
- Open source project contributions and portfolios

---

**Author**: mp10  
**Coding Assistant**: TGC-11082025  
**Total Scripts**: 210 professional implementations  
**Creation Date**: August 2025  
**Python Version**: 3.10+ compatible