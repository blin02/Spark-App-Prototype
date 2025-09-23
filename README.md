# Spark-App-Prototype

# 📋Overview:
I've noticed that many Spark applications don't apply best practices. Spark applications are essentially software. 
We should be able to apply the same coding best practices to Spark application as to the regular non-Spark applications.
This project creates a simple ETL data pipeline that ingests and transforms donation data using Pyspark. 
It demonstrates software development coding best practices by applying design patterns and object orientation programing principles. 


## 🔧 Components

### 1. **Ingestion**
- Reads JSON/CSV/Parquet files using Spark DataFrame
- Validates data types, ranges, and formats
- Saves cleaned data to a staging place

### 2. **Transformation**
- Adds derived features: donation date
- Computes aggregated metrics:
  - Total donations per day
- Saves outputs to the final storage


## Project structure:
There are 2 major layers:
- service layer: service classes (business logic layer)
- process layer: process used as main entries for Python jobs


Folder structure:
```
|-- config
|-- src
|  |-- config
|  |-- constant
|  |-- container
|  |-- great_expectations
|  |-- process
|  |-- service
|  |-- util
|-- tests
|  |-- resources
|  |-- process
|  |-- service
|-- Pipfile
|-- pyproject.toml
|-- README.md
```

- [config](config/) directory: setting files for different environments
- [src](src/) directory: root of source code 
- [tests](tests/) directory: root of test source code
- [pyproject.toml](pyproject.toml): This file is the heart of modern Python packaging. It defines the project's metadata and build system.
- [READEME.md](README.md): A good description of your project.


## Important Modules and Libraries
- **Interface and Class implementation**: Python's **ABC module** is used to achieve this. Link: https://docs.python.org/3.9/library/abc.html
- **Dependency Injection**: dependency-injector library is used to achieve Dependency Injection. Container is used to retrieve/inject the actual service implementation needed during runtime.
Pypi link: https://pypi.org/project/dependency-injector/. Documentation: https://python-dependency-injector.ets-labs.org/ 
- **Schema validation**: **Great Expectations** is an open-source Python library designed to help maintain data quality and validate data pipelines. It provides a framework for defining "Expectations" about your data. It supports Spark. Documentation: https://docs.greatexpectations.io/docs/core/introduction/. 
I am not a big fan of Great Expectations. Its documentation is not clear and news users might find hard to get started.
- **Configuration**: 
  - Configurations for different environments are created in the [config](config) folder. Loading of config is handled by the "Container" class in the "process" folder, which inherits the "DeclarativeContainer" in the dependency-injector. 
  Configuration path can be passed to the entry point of the code or set as a environment variables. 
  - Logging configuration is not handled by Container. It could be set via environment variables (See [logging_setup.py](src/config/logging_setup.py))
  - Default settings are in the [src/config](src/config) folder as Python code. This is easier for local testing so that we don't need to pass the configuration file path or set it in an evnironment variable.


## 🛠️ How to Run

### Local without Spark Installed
```bash
# Ingestion Process
python process/ingest_process.py --source_data_path <source_data_path> --output_dir_path <output_dir_path> --file_type <file_type> --data_source <data_source> --app_config_path <app_config_path>

# Transformation Process
python process/transformation_process.py --source_data_path <source_data_path> --output_dir_path <output_dir_path> --file_type <file_type> --app_config_path <app_config_path>


```

### Spark-submit:
Example of Submit to a YARN Cluster:
```bash
# Ingestion Process
spark-submit --master yarn --deploy-mode process/ingest_process.py --source_data_path <source_data_path> --output_dir_path <output_dir_path> --file_type <file_type> --data_source <data_source> --app_config_path <app_config_path>

# Transformation Process
spark-submit --master yarn --deploy-mode process/transformation_process.py --source_data_path <source_data_path> --output_dir_path <output_dir_path> --file_type <file_type>
```


## How to Run Test
Pytest is used for testing the application
```bash
# Test the whole app
 pytest

# Example of Test a class or module
pytest tests/service/test_base_service.py
```

Test coverage will be checked during testing. It is configured in the pyproject.toml. Setting can be overwritten if set from command line.
```bash
pytest --cov=src/service 
```
## Virtual Env and Dependency Management
Pipenv is recommended, which is a Python virtualenv management tool that combines pip, virtualenv, and Pipfile into a single unified interface. 
It creates and manages virtual environments for your projects automatically, while also maintaining a Pipfile for package requirements and a Pipfile.lock for deterministic builds.

https://pipenv.pypa.io/en/latest/


## Packing Project
Distributing your Python code in a standardized, efficient format is crucial for sharing your work and ensuring it's easily usable by others. 
The "wheel" format is the modern standard for Python distributions, offering faster installation and greater reliability compared to older formats.

### Installing the Build Tools:

You'll need the build package to create your wheel file. It's best to install it in your project's virtual environment:
```commandline
pip install build
```

### Building the Wheel:

Once you have your pyproject.toml configured and build installed, creating the wheel is a single command executed in the root of your project directory:
```commandline
python -m build
```

This command will create a dist/ directory in your project root. Inside this directory, there will be 2 files.
The .whl file is the packaged project, ready to be installed by pip or uploaded to the Python Package Index (PyPI).
- `spark_app_demo-0.1.0-py3-none-any.whl`: This is the wheel file.
- `spark_app_demo-0.1.0.tar.gz`: This is a source distribution (sdist).

**Note**: One needs to manually copy the dependencies from the [packages] section in Pipfile into the dependencies list in the [pyproject.toml](pyproject.toml).
There is no universally adopted, standard tool to automatically convert a Pipfile directly into packaging metadata.
