def run_exercise(celsius=None):
    output = []

    # Helper function to safely convert string to float, handling comma as decimal
    def safe_float(s):
        if isinstance(s, (int, float)):
            return float(s)
        return float(s.replace(',', '.'))

    if celsius is not None:
        try:
            temp_c = safe_float(celsius) # Use safe_float here
            fahrenheit = (temp_c * 9 / 5) + 32
            output.append(f"{temp_c}°C é equivalente a {fahrenheit:.2f}°F.")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite um número válido para a temperatura (use '.' ou ',' para decimais).")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Conversor de Temperatura (Celsius para Fahrenheit) *****")
            celsius_str = input("Digite a temperatura em Celsius (ex: 25.5 ou 25,5; ou 'sair' para finalizar): ") # Update prompt
            
            if celsius_str.lower() == 'sair':
                output_cli.append("Finalizando o conversor de temperatura.")
                break
            
            try:
                celsius_val = safe_float(celsius_str) # Use safe_float here
                fahrenheit = (celsius_val * 9 / 5) + 32
                output_cli.append(f"{celsius_val}°C é equivalente a {fahrenheit:.2f}°F.")
            except ValueError:
                output_cli.append("Entrada inválida. Por favor, digite um número válido para a temperatura (use '.' ou ',' para decimais) ou 'sair'.") # Update error message
            except Exception as e:
                output_cli.append(f"Ocorreu um erro inesperado: {e}")
            output.extend(output_cli)
            if "Finalizando o conversor de temperatura." in output_cli:
                break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
