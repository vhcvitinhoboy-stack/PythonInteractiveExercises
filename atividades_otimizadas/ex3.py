def run_exercise(number=None):
    output = []

    if number is not None:
        try:
            num = int(number)
            if num % 2 == 0:
                output.append(f"O número {num} é PAR.")
            else:
                output.append(f"O número {num} é ÍMPAR.")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite um número inteiro válido.")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Verificador de Par ou Ímpar *****")
            numero_str = input("Digite um número inteiro (ou 'sair' para finalizar): ")
            
            if numero_str.lower() == 'sair':
                output_cli.append("Finalizando o verificador.")
                break
            
            try:
                numero = int(numero_str)
                if numero % 2 == 0:
                    output_cli.append(f"O número {numero} é PAR.")
                else:
                    output_cli.append(f"O número {numero} é ÍMPAR.")
            except ValueError:
                output_cli.append("Entrada inválida. Por favor, digite um número inteiro válido ou 'sair'.")
            except Exception as e:
                output_cli.append(f"Ocorreu um erro inesperado: {e}")
            output.extend(output_cli)
            if "Finalizando o verificador." in output_cli:
                break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
