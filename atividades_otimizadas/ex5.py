def run_exercise(number=None):
    output = []

    if number is not None:
        try:
            num = int(number)
            output.append(f"\nTabuada do {num}:")
            for i in range(1, 11):
                resultado = num * i
                output.append(f"{num} x {i} = {resultado}")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite um número inteiro válido.")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Gerador de Tabuada *****")
            numero_str = input("Digite um número inteiro para ver a tabuada (ou 'sair' para finalizar): ")
            
            if numero_str.lower() == 'sair':
                output_cli.append("Finalizando o gerador de tabuada.")
                break
            
            try:
                numero = int(numero_str)
                output_cli.append(f"\nTabuada do {numero}:")
                for i in range(1, 11):
                    resultado = numero * i
                    output_cli.append(f"{numero} x {i} = {resultado}")
            except ValueError:
                output_cli.append("Entrada inválida. Por favor, digite um número inteiro válido ou 'sair'.")
            except Exception as e:
                output_cli.append(f"Ocorreu um erro inesperado: {e}")
            output.extend(output_cli)
            if "Finalizando o gerador de tabuada." in output_cli:
                break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
