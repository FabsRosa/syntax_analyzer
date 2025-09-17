# Analisador Sintático Preditivo LL(1) para Expressões Aritméticas
# Autor: Fabrício Rosa, Virgínia Aguiar dos Santos
# Data: 17/09/2025

# Tabela de análise LL(1)
M = {
    'E': {
        'id': ['T', 'E\''],
        '(': ['T', 'E\'']
    },
    'E\'': {
        '+': ['+', 'T', 'E\''],
        ')': ['ε'],
        '$': ['ε']
    },
    'T': {
        'id': ['F', 'T\''],
        '(': ['F', 'T\'']
    },
    'T\'': {
        '+': ['ε'],
        '*': ['*', 'F', 'T\''],
        ')': ['ε'],
        '$': ['ε']
    },
    'F': {
        'id': ['id'],
        '(': ['(', 'E', ')']
    }
}

def format_list(items):
    return ", ".join(f"'{item}'" for item in items)

def extrair_lexema(linha):
    conteudo = linha.strip().strip('<>').strip()
    
    if ',' in conteudo:
        partes = conteudo.split(',', 1)
        lexema = partes[1].strip()
    else:
        lexema = conteudo
    
    return lexema

def ler_tokens(arquivo):
    tokens = []
    try:
        with open(arquivo, 'r') as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    lexema = extrair_lexema(linha)
                    tokens.append(lexema)
                    
    except FileNotFoundError:
        print("─" * 6)
        print(f"\n· Arquivo '{arquivo}' não encontrado.\n")
        return []
    
    if tokens and tokens[-1] != '$':
        tokens.append('$')
    elif not tokens:
        tokens = ['$']
    
    return tokens

def analisador_sintatico(tokens):
    stack = ['$', 'E']
    index = 0
    current_token = tokens[index]
    
    print("· Iniciando análise sintática:\n")
    print(f"  Pilha: {format_list(stack)}")
    print(f"  Entrada: {format_list(tokens[index:])}")
    print("─" * 6)
    
    while stack:
        top = stack.pop()
        
        if top == current_token:
            if top == '$':
                print("─" * 6)
                print("\n· Cadeia aceita! A expressão está sintaticamente correta.\n")
                return True

            print(f"  Casamento do terminal: '{top}'")
            index += 1

            if index < len(tokens):
                current_token = tokens[index]
            else:
                current_token = None

        elif top in M:
            if current_token in M[top]:
                production = M[top][current_token]
                print(f"  Expandindo {top} -> {' '.join(production)}")

                if production == ['ε']:
                    continue
                else:
                    for symbol in reversed(production):
                        stack.append(symbol)
            else:
                print(f"\n· SyntaxError: Não há produção definida para o não-terminal '{top}'")
                print(f"· Token atual: '{current_token}'")
                print(f"· Tokens esperados: {format_list(M[top].keys())}\n")
                return False

        else:
            print("─" * 6)
            print(f"\n· SyntaxError: Terminal inesperado na entrada")
            print(f"· Esperado: '{top}'")
            print(f"· Encontrado: '{current_token}'\n")
            return False
        
        print(f"  Pilha: {format_list(stack)}")

        if current_token:
            print(f"  Entrada atual: '{current_token}'")
            
        print(f"  Próximos tokens: {format_list(tokens[index:])}")
        print("─" * 6)
    
    print("─" * 6)
    print("\n· SyntaxError: Cadeia não aceita! A pilha esvaziou antes do fim da entrada.\n")
    return False

def main():
    print("\n  Analisador Sintático Preditivo LL(1)")
    print("┌────────────────────────┐")
    print("│ Expressões Aritméticas │")
    print("└────────────────────────┘\n")
    print("· Lendo tokens do arquivo 'tokens.txt'\n")
    
    # Lê os tokens escritos no arquivo txt
    tokens = ler_tokens('tokens.txt')
    
    if not tokens:
        print("· Nenhum token encontrado. Verifique o arquivo 'tokens.txt'\n")
        return
    
    print(f"· Tokens identificados: {format_list(tokens)}\n")
    
    analisador_sintatico(tokens)

if __name__ == "__main__":
    main()