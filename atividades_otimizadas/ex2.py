def run_exercise(num1=None, num2=None, operation=None):
    output = []

    # Helper function to safely convert string to float, handling comma as decimal
    def safe_float(s):
        if isinstance(s, (int, float)):
            return float(s)
        return float(s.replace(',', '.'))

    if all(arg is not None for arg in [num1, num2, operation]):
        try:
            n1 = safe_float(num1)
            n2 = safe_float(num2)
            
            resultado = None
            if operation == '+':
                resultado = n1 + n2
                output.append(f"Resultado da Adição: {n1} + {n2} = {resultado}")
            elif operation == '-':
                resultado = n1 - n2
                output.append(f"Resultado da Subtração: {n1} - {n2} = {resultado}")
            elif operation == '*':
                resultado = n1 * n2
                output.append(f"Resultado da Multiplicação: {n1} * {n2} = {resultado}")
            elif operation == '/':
                if n2 != 0:
                    resultado = n1 / n2
                    output.append(f"Resultado da Divisão: {n1} / {n2} = {resultado}")
                else:
                    output.append("Erro: Divisão por zero não é permitida.")
            else:
                output.append("Erro: Operação inválida.")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite números válidos (use '.' ou ',' para decimais).")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Nova Operação *****")
            try:
                num1_str = input("Digite o primeiro número (ex: 5.5 ou 5,5; ou 'sair' para finalizar): ")
                if num1_str.lower() == 'sair':
                    output_cli.append("Finalizando a calculadora.")
                    break
                n1 = safe_float(num1_str)

                num2_str = input("Digite o segundo número (ex: 2.3 ou 2,3): ")
                if num2_str.lower() == 'sair':
                    output_cli.append("Finalizando a calculadora.")
                    break
                n2 = safe_float(num2_str)
                
                while True:
                    output_cli.append("\nEscolha a operação:")
                    output_cli.append("  + (Adição)")
                    output_cli.append("  - (Subtração)")
                    output_cli.append("  * (Multiplicação)")
                    output_cli.append("  / (Divisão)")
                    
                    operacao = input("Digite o símbolo da operação desejada (+, -, *, /): ")
                    
                    if operacao == '+':
                        resultado = n1 + n2
                        output_cli.append(f"Resultado da Adição: {n1} + {n2} = {resultado}")
                        break
                    elif operacao == '-':
                        resultado = n1 - n2
                        output_cli.append(f"Resultado da Subtração: {n1} - {n2} = {resultado}")
                        break
                    elif operacao == '*':
                        resultado = n1 * n2
                        output_cli.append(f"Resultado da Multiplicação: {n1} * {n2} = {resultado}")
                        break
                    elif operacao == '/':
                        if n2 != 0:
                            resultado = n1 / n2
                            output_cli.append(f"Resultado da Divisão: {n1} / {n2} = {resultado}")
                            break
                        else:
                            output_cli.append("Erro: Divisão por zero não é permitida.")
                            output_cli.append("***** Por favor, escolha outra operação ou reinicie com novos números. *****")
                    else:
                        output_cli.append("Erro: Operação inválida.")
                        output_cli.append("***** Por favor, escolha entre +, -, *, / para continuar. *****")
            except ValueError:
                output_cli.append("Entrada inválida. Por favor, digite um número válido (use '.' ou ',' para decimais).")
            except Exception as e:
                output_cli.append(f"Ocorreu um erro inesperado: {e}")
            output.extend(output_cli)
            if "Finalizando a calculadora." in output_cli:
                break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
