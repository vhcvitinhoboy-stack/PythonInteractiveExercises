import sys
import os
import importlib.util
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- START MODIFICATION ---
# Determine the base path for bundled resources
if getattr(sys, 'frozen', False):
    # If the application is run as a bundle (e.g., by PyInstaller)
    bundle_dir = sys._MEIPASS
else:
    # If the application is run in a normal Python environment
    bundle_dir = os.path.dirname(os.path.abspath(__file__))

# EXERCISES_PATH should now correctly point to the bundled 'atividades_otimizadas'
# It's directly inside the bundle_dir because of --add-data "SOURCE:atividades_otimizadas"
EXERCISES_PATH = os.path.join(bundle_dir, 'atividades_otimizadas')

# Ensure templates and static folders are correctly located
# They are also directly inside the bundle_dir
app.template_folder = os.path.join(bundle_dir, 'templates')
app.static_folder = os.path.join(bundle_dir, 'static')

# Add the exercises path to sys.path for module discovery
sys.path.insert(0, EXERCISES_PATH)
# --- END MODIFICATION ---

# --- START DEBUG PRINTS ---
print(f"DEBUG: sys.frozen = {getattr(sys, 'frozen', False)}")
print(f"DEBUG: bundle_dir = {bundle_dir}")
print(f"DEBUG: EXERCISES_PATH = {EXERCISES_PATH}")
print(f"DEBUG: app.template_folder = {app.template_folder}")
print(f"DEBUG: app.static_folder = {app.static_folder}")
print(f"DEBUG: sys.path (first entry) = {sys.path[0]}")
# --- END DEBUG PRINTS ---

# Define a dictionary to map exercise names to their modules
exercise_modules = {}
for i in range(1, 9): # Assuming ex1.py to ex8.py
    try:
        module_name = f"ex{i}"
        module_file_path = os.path.join(EXERCISES_PATH, f"{module_name}.py")
        print(f"DEBUG: Attempting to import {module_name} from {module_file_path}") # DEBUG PRINT
        
        spec = importlib.util.spec_from_file_location(module_name, module_file_path)
        if spec is None:
            print(f"DEBUG: Spec not found for {module_name} at {module_file_path}") # DEBUG PRINT
            continue # Skip to next module if spec not found

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        if hasattr(module, 'run_exercise') and callable(module.run_exercise):
            exercise_modules[module_name] = module.run_exercise
            print(f"DEBUG: Successfully loaded {module_name}") # DEBUG PRINT
        else:
            print(f"Warning: Module {module_name} does not have a callable 'run_exercise' function.")
    except ImportError as ie:
        print(f"Warning: Could not import module {module_name} from {module_file_path}. Error: {ie}") # DEBUG PRINT
    except Exception as e:
        print(f"Error importing {module_name} from {module_file_path}: {e}") # DEBUG PRINT

print(f"DEBUG: Loaded exercise_modules keys: {exercise_modules.keys()}") # DEBUG PRINT

@app.route('/')
def index():
    exercises = sorted(exercise_modules.keys())
    return render_template('index.html', exercises=exercises)

@app.route('/api/run_exercise', methods=['POST'])
def api_run_exercise():
    data = request.get_json()
    exercise_name = data.get('exercise_name')
    inputs = data.get('inputs', {}) # Inputs will be a dictionary

    if exercise_name not in exercise_modules:
        return jsonify({'error': f"Exercício '{exercise_name}' não encontrado."}), 404

    exercise_func = exercise_modules[exercise_name]
    
    try:
        # Special handling for exercises that expect lists
        if exercise_name == 'ex4': # Student Situation
            notes = [inputs.get('note1'), inputs.get('note2'), inputs.get('note3')]
            # Filter out None values if not all notes are provided
            args = {'notes': [n for n in notes if n is not None]}
        elif exercise_name == 'ex7': # Average of Five Numbers
            numbers = [inputs.get('num1'), inputs.get('num2'), inputs.get('num3'), inputs.get('num4'), inputs.get('num5')]
            args = {'numbers': [n for n in numbers if n is not None]}
        else:
            args = inputs # For other exercises, inputs directly map to arguments

        result = exercise_func(**args)
        return jsonify({'output': result})
    except Exception as e:
        return jsonify({'error': f"Ocorreu um erro ao executar o exercício: {str(e)}"}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
