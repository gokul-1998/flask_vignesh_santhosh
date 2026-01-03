## Flask learning

1) how to create a virtual environment
```bash
python -m venv venv
```
2) how to activate the virtual environment
```bash
# On Windows
venv\Scripts\activate               

# On macOS/Linux
source venv/bin/activate
```
3) what is virtual environment
A virtual environment is an isolated Python environment that allows you to manage dependencies for different projects separately. This helps to avoid conflicts between packages and ensures that each project has its own set of dependencies.

4) why do we need virtual environment
We need virtual environments to:
- Isolate project dependencies
- Avoid version conflicts
- Maintain a clean global Python environment
- Facilitate collaboration on projects with different dependencies          

5) how to install flask in virtual environment
```bash
pip install Flask
```

6) how to deactivate virtual environment
```bash
deactivate
```