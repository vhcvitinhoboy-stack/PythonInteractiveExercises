def run_exercise(numbers=None):
    output = []

    # Helper function to safely convert string to float, handling comma as decimal
    def safe_float(s):
        if isinstance(s, (int, float)):
            return float(s)
        return float(s.replace(',', '.'))

    if numbers is not None:
        try:
            valid_numbers = [safe_float(n) for n in numbers] # Use safe_float here
            if len(valid_numbers) != 5:
                output.append("Erro: São necessários exatamente 5 números.")
                return "\n".join(output)

            soma = sum(valid_numbers)
            media = soma / len(valid_numbers)
            
            output.append(f"\nOs números digitados foram: {valid_numbers}")
            output.append(f"A soma dos números é: {soma}")
            output.append(f"A média dos números é: {media:.2f}")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite números válidos (use '.' ou ',' para decimais).")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Calculador de Média de Cinco Números *****")
            numeros_cli = []
            soma_cli = 0
            
            for i in range(1, 6):
                while True:
                    num_str = input(f"Digite o {i}º número (ex: 10.5 ou 10,5; ou 'sair' para finalizar): ") # Update prompt
                    if num_str.lower() == 'sair':
                        output_cli.append("Finalizando o calculador de média.")
                        output.extend(output_cli)
                        return "\n".join(output)
                    try:
                        num = safe_float(num_str) # Use safe_float here
                        numeros_cli.append(num)
                        soma_cli += num
                        break
                    except ValueError:
                        output_cli.append("Entrada inválida. Por favor, digite um número válido (use '.' ou ',' para decimais).") # Update error message
            
            if not numeros_cli:
                output_cli.append("Nenhum número foi digitado para calcular a média.")
                output.extend(output_cli)
                continue
                
            media = soma_cli / len(numeros_cli)
            
            output_cli.append(f"\nOs números digitados foram: {numeros_cli}")
            output_cli.append(f"A soma dos números é: {soma_cli}")
            output_cli.append(f"A média dos números é: {media:.2f}")
            output.extend(output_cli)
            break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
