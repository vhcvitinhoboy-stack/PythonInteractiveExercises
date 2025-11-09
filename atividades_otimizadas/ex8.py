def run_exercise(weight=None, height=None):
    output = []

    # Helper function to safely convert string to float, handling comma as decimal
    def safe_float(s):
        if isinstance(s, (int, float)):
            return float(s)
        return float(s.replace(',', '.'))

    if weight is not None and height is not None:
        try:
            peso = safe_float(weight) # Use safe_float here
            altura = safe_float(height) # Use safe_float here

            if peso <= 0 or altura <= 0:
                output.append("Erro: Peso e altura devem ser valores positivos.")
                return "\n".join(output)

            imc = peso / (altura * altura)
            output.append(f"\nSeu Índice de Massa Corporal (IMC) é: {imc:.2f}")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite números válidos para peso e altura (use '.' ou ',' para decimais).")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Calculador de IMC *****")
            
            peso_str = input("Digite seu peso em quilogramas (ex: 70.5 ou 70,5; ou 'sair' para finalizar): ") # Update prompt
            if peso_str.lower() == 'sair':
                output_cli.append("Finalizando o calculador de IMC.")
                break
            
            altura_str = input("Digite sua altura em metros (ex: 1.75 ou 1,75; ou 'sair' para finalizar): ") # Update prompt
            if altura_str.lower() == 'sair':
                output_cli.append("Finalizando o calculador de IMC.")
                break
                
            try:
                peso = safe_float(peso_str) # Use safe_float here
                altura = safe_float(altura_str) # Use safe_float here

                if peso <= 0 or altura <= 0:
                    output_cli.append("Erro: Peso e altura devem ser valores positivos.")
                    output.extend(output_cli)
                    continue

                imc = peso / (altura * altura)
                output_cli.append(f"\nSeu Índice de Massa Corporal (IMC) é: {imc:.2f}")
            except ValueError:
                output_cli.append("Entrada inválida. Por favor, digite números válidos para peso e altura (use '.' ou ',' para decimais).") # Update error message
            except Exception as e:
                output_cli.append(f"Ocorreu um erro inesperado: {e}")
            output.extend(output_cli)
            if "Finalizando o calculador de IMC." in output_cli:
                break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
