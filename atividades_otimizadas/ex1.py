from datetime import datetime

def run_exercise(birth_year=None):
    output = []
    ano_atual = datetime.now().year

    if birth_year is not None:
        try:
            ano_nascimento = int(birth_year)
            idade = ano_atual - ano_nascimento
            output.append(f"Sua idade atual é: {idade} anos.")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite um ano válido.")
        except Exception as e:
            output.append(f"Ocorreu um erro: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            try:
                ano_nascimento_str = input("Digite o ano de nascimento (ou 'sair' para finalizar): ")
                if ano_nascimento_str.lower() == 'sair':
                    output.append("Finalizando o programa.")
                    break
                
                ano_nascimento = int(ano_nascimento_str)
                idade = ano_atual - ano_nascimento
                output.append(f"Sua idade atual é: {idade} anos.")
            except ValueError:
                output.append("Entrada inválida. Por favor, digite um ano válido ou 'sair'.")
            except Exception as e:
                output.append(f"Ocorreu um erro: {e}")
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
