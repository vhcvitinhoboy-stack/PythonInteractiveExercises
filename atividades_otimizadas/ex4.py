def run_exercise(notes=None):
    output = []

    # Helper function to safely convert string to float, handling comma as decimal
    def safe_float(s):
        if isinstance(s, (int, float)):
            return float(s)
        return float(s.replace(',', '.'))

    if notes is not None:
        try:
            valid_notes = [safe_float(n) for n in notes] # Use safe_float here
            if len(valid_notes) != 3:
                output.append("Erro: São necessárias exatamente 3 notas.")
                return "\n".join(output)

            for nota in valid_notes:
                if not (0 <= nota <= 10):
                    output.append("Erro: As notas devem estar entre 0 e 10.")
                    return "\n".join(output)

            media = sum(valid_notes) / len(valid_notes)
            output.append(f"\nMédia do aluno: {media:.2f}")

            if media >= 7.0:
                output.append("Situação: APROVADO")
            elif 5.0 <= media <= 6.9:
                output.append("Situação: RECUPERAÇÃO")
            else:
                output.append("Situação: REPROVADO")
        except ValueError:
            output.append("Entrada inválida. Por favor, digite números válidos para as notas (use '.' ou ',' para decimais).")
        except Exception as e:
            output.append(f"Ocorreu um erro inesperado: {e}")
        return "\n".join(output)
    else: # CLI execution
        while True:
            output_cli = []
            output_cli.append("\n***** Verificador de Situação do Aluno *****")
            notas_cli = []
            
            for i in range(1, 4):
                while True:
                    nota_str = input(f"Digite a {i}ª nota (ex: 7.5 ou 7,5; ou 'sair' para finalizar): ") # Update prompt
                    if nota_str.lower() == 'sair':
                        output_cli.append("Finalizando o verificador.")
                        output.extend(output_cli)
                        return "\n".join(output)
                    try:
                        nota = safe_float(nota_str) # Use safe_float here
                        if 0 <= nota <= 10:
                            notas_cli.append(nota)
                            break
                        else:
                            output_cli.append("Nota inválida. Por favor, digite um valor entre 0 e 10.")
                    except ValueError:
                        output_cli.append("Entrada inválida. Por favor, digite um número válido para a nota (use '.' ou ',' para decimais).") # Update error message
            
            if not notas_cli:
                output_cli.append("Nenhuma nota foi digitada.")
                output.extend(output_cli)
                continue
                
            media = sum(notas_cli) / len(notas_cli)
            output_cli.append(f"\nMédia do aluno: {media:.2f}")

            if media >= 7.0:
                output_cli.append("Situação: APROVADO")
            elif 5.0 <= media <= 6.9:
                output_cli.append("Situação: RECUPERAÇÃO")
            else:
                output_cli.append("Situação: REPROVADO")
            output.extend(output_cli)
            break
        return "\n".join(output)

if __name__ == "__main__":
    print(run_exercise())
