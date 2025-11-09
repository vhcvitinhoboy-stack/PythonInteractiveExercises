import os
import importlib

def display_menu():
    # Get all exercise files (ex1.py, ex2.py, etc.)
    exercise_files = sorted([f for f in os.listdir('.') if f.startswith('ex') and f.endswith('.py')])
    
    if not exercise_files:
        print("Nenhum exercício encontrado no diretório atual.")
        return

    print("\n--- Menu de Exercícios ---")
    for i, ex_file in enumerate(exercise_files):
        print(f"{i+1}. {ex_file.replace('.py', '')}")
    print("0. Sair")
    print("--------------------------")

    while True:
        choice = input("Escolha um exercício para executar (0 para sair): ")
        if choice == '0':
            print("Saindo do programa.")
            break
        
        try:
            index = int(choice) - 1
            if 0 <= index < len(exercise_files):
                selected_file = exercise_files[index]
                module_name = selected_file.replace('.py', '')
                
                print(f"\n--- Executando {selected_file} ---")
                try:
                    # Dynamically import the module
                    # Use importlib.util and importlib.machinery for more robust dynamic imports
                    # For simplicity here, assuming modules are directly in the path
                    spec = importlib.util.spec_from_file_location(module_name, selected_file)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)

                    # Call the run_exercise function within the module
                    if hasattr(module, 'run_exercise') and callable(module.run_exercise):
                        module.run_exercise()
                    else:
                        print(f"Erro: O arquivo {selected_file} não possui a função 'run_exercise()'.")
                except ImportError:
                    print(f"Erro: Não foi possível importar o módulo {module_name}.")
                except Exception as e:
                    print(f"Ocorreu um erro ao executar {selected_file}: {e}")
                print(f"--- Fim da execução de {selected_file} ---\n")
            else:
                print("Escolha inválida. Por favor, digite um número da lista.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

if __name__ == "__main__":
    display_menu()
