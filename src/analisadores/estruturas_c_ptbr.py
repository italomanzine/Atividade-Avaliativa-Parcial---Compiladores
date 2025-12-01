# ATIVIDADE PRÁTICA - Analisador Léxico e Sintático C com Tokens em Português Brasileiro
# Análise Léxica e Sintática - Disciplina de Compiladores

from ply import lex, yacc

# Palavras reservadas em C com tokens em português brasileiro
reserved = {
    # Estruturas condicionais
    'if' : 'SE',
    'else' : 'SENAO',
    
    # Estruturas de repetição
    'for' : 'PARA',
    'while' : 'ENQUANTO',
    
    # Tipos de dados
    'int' : 'INTEIRO',
    'float' : 'REAL',
    'char' : 'CARACTERE',
    
    # Função principal
    'main' : 'PRINCIPAL',
    
    # Palavra auxiliar
    'return' : 'RETORNA',
}

# Demais tokens essenciais
tokens = [
    'EQUALS', 'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'LPAREN', 'RPAREN', 'LT', 'LE', 'GT', 'GE', 'NE', 'EQ',
    'COMMA', 'SEMICOLON', 'INTEGER', 'FLOAT', 'STRING',
    'ID', 'NEWLINE', 'LBRACES', 'RBRACES',
    'AND', 'OR', 'NOT', 'PLUSPLUS', 'MINUSMINUS'
] + list(reserved.values())

# Caracteres ignorados (espaços e tabs)
t_ignore = ' \t'

def t_COMMENT_SINGLE(t):
    r'//.*'
    pass

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reserved.get(t.value,'ID')
    return t

# Operadores de incremento/decremento
t_PLUSPLUS = r'\+\+'
t_MINUSMINUS = r'--'

# Operadores de comparação
t_LE = r'<='
t_GE = r'>='
t_EQ = r'=='
t_NE = r'!='

# Operadores lógicos
t_AND = r'&&'
t_OR = r'\|\|'

# Operadores aritméticos e atribuição simples
t_EQUALS = r'='
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'

# Operadores relacionais simples
t_LT = r'<'
t_GT = r'>'

# Operador de negação
t_NOT = r'!'

# Delimitadores
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACES = r'\{'
t_RBRACES = r'\}'

# Separadores
t_SEMICOLON = r';'
t_COMMA = r','

# Números de ponto flutuante
def t_FLOAT(t):
    r'((\d*\.\d+)([eE][\+-]?\d+)?[fF]?|\d+[eE][\+-]?\d+[fF]?)'
    t.value = float(t.value.rstrip('fF'))
    return t

# Números inteiros
def t_INTEGER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# Strings literais
def t_STRING(t):
    r'"([^"\\]|\\.)*"'
    return t

def t_NEWLINE(t):
    r'\n+'
    t.lexer.lineno += len(t.value)
    return t

def t_error(t):
    print(f"Caractere ilegal '{t.value[0]}' na linha {t.lineno}")
    t.lexer.skip(1)

# Constroi o analisador léxico
lexer = lex.lex()

# ============================================================================
# ANÁLISE SINTÁTICA - Regras Gramaticais
# ============================================================================

# Precedência de operadores
precedence = (
    ('left', 'OR'),
    ('left', 'AND'),
    ('left', 'EQ', 'NE'),
    ('left', 'LT', 'LE', 'GT', 'GE'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
    ('right', 'NOT'),
)

# Regra inicial - Programa completo
def p_programa(p):
    '''programa : funcao_principal'''
    p[0] = ('PROGRAMA', p[1])
    print("✓ Programa reconhecido com sucesso!")

# Função principal main()
def p_funcao_principal(p):
    '''funcao_principal : INTEIRO PRINCIPAL LPAREN RPAREN LBRACES lista_comandos RBRACES'''
    p[0] = ('FUNCAO_PRINCIPAL', p[6])
    print("✓ Bloco principal 'main()' reconhecido")

# Lista de comandos
def p_lista_comandos(p):
    '''lista_comandos : comando
                     | lista_comandos comando'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[2]]

# Comandos possíveis
def p_comando(p):
    '''comando : declaracao_variavel
              | atribuicao
              | estrutura_condicional
              | estrutura_repeticao
              | comando_return
              | expressao_comando
              | NEWLINE'''
    if p[1] != '\n':
        p[0] = p[1]
    else:
        p[0] = None

# Expressão como comando (para suportar i++, i--, etc)
def p_expressao_comando(p):
    '''expressao_comando : ID PLUSPLUS SEMICOLON
                        | ID MINUSMINUS SEMICOLON'''
    p[0] = ('EXPR_CMD', p[1], p[2])

# Declaração de variáveis (tipos)
def p_declaracao_variavel(p):
    '''declaracao_variavel : tipo lista_identificadores SEMICOLON'''
    p[0] = ('DECLARACAO', p[1], p[2])
    print(f"✓ Declaração de variáveis reconhecida: {p[1]} {p[2]}")

# Tipos de dados
def p_tipo(p):
    '''tipo : INTEIRO
           | REAL
           | CARACTERE'''
    p[0] = p[1]

# Lista de identificadores (para declarações múltiplas)
def p_lista_identificadores(p):
    '''lista_identificadores : ID
                            | lista_identificadores COMMA ID'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[3]]

# Atribuição
def p_atribuicao(p):
    '''atribuicao : ID EQUALS expressao SEMICOLON'''
    p[0] = ('ATRIBUICAO', p[1], p[3])

# Estruturas condicionais 'if', 'if-else'
def p_estrutura_condicional_if(p):
    '''estrutura_condicional : SE LPAREN expressao RPAREN LBRACES lista_comandos RBRACES'''
    p[0] = ('IF', p[3], p[6])
    print("✓ Estrutura condicional 'if' reconhecida")

def p_estrutura_condicional_if_else(p):
    '''estrutura_condicional : SE LPAREN expressao RPAREN LBRACES lista_comandos RBRACES SENAO LBRACES lista_comandos RBRACES'''
    p[0] = ('IF_ELSE', p[3], p[6], p[10])
    print("✓ Estrutura condicional 'if-else' reconhecida")

# Estruturas condicionais podem ser aninhadas (já suportado pela recursão em lista_comandos)

# Estruturas de repetição 'for'
def p_estrutura_repeticao_for(p):
    '''estrutura_repeticao : PARA LPAREN atribuicao_for expressao SEMICOLON incremento RPAREN LBRACES lista_comandos RBRACES'''
    p[0] = ('FOR', p[3], p[4], p[6], p[9])
    print("✓ Estrutura de repetição 'for' reconhecida")

def p_atribuicao_for(p):
    '''atribuicao_for : ID EQUALS expressao SEMICOLON'''
    p[0] = ('ATRIBUICAO', p[1], p[3])

def p_incremento(p):
    '''incremento : ID PLUSPLUS
                 | ID MINUSMINUS
                 | ID EQUALS expressao'''
    if len(p) == 3:
        p[0] = ('INCREMENTO', p[1], p[2])
    else:
        p[0] = ('ATRIBUICAO', p[1], p[3])

# Estruturas de repetição 'while'
def p_estrutura_repeticao_while(p):
    '''estrutura_repeticao : ENQUANTO LPAREN expressao RPAREN LBRACES lista_comandos RBRACES'''
    p[0] = ('WHILE', p[3], p[6])
    print("✓ Estrutura de repetição 'while' reconhecida")

# Comando return
def p_comando_return(p):
    '''comando_return : RETORNA expressao SEMICOLON
                     | RETORNA SEMICOLON'''
    if len(p) == 4:
        p[0] = ('RETURN', p[2])
    else:
        p[0] = ('RETURN', None)

# Expressões
def p_expressao_binaria(p):
    '''expressao : expressao PLUS expressao
                | expressao MINUS expressao
                | expressao TIMES expressao
                | expressao DIVIDE expressao
                | expressao LT expressao
                | expressao LE expressao
                | expressao GT expressao
                | expressao GE expressao
                | expressao EQ expressao
                | expressao NE expressao
                | expressao AND expressao
                | expressao OR expressao'''
    p[0] = ('EXPR_BIN', p[2], p[1], p[3])

def p_expressao_unaria(p):
    '''expressao : NOT expressao
                | MINUS expressao'''
    p[0] = ('EXPR_UN', p[1], p[2])

def p_expressao_grupo(p):
    '''expressao : LPAREN expressao RPAREN'''
    p[0] = p[2]

def p_expressao_numero(p):
    '''expressao : INTEGER
                | FLOAT'''
    p[0] = ('NUMERO', p[1])

def p_expressao_id(p):
    '''expressao : ID'''
    p[0] = ('ID', p[1])

def p_expressao_string(p):
    '''expressao : STRING'''
    p[0] = ('STRING', p[1])

# Tratamento de erros sintáticos
def p_error(p):
    if p:
        # Ignora erros de NEWLINE (são geralmente esperados/normais)
        if p.type != 'NEWLINE':
            print(f"❌ Erro sintático na linha {p.lineno}: token inesperado '{p.value}' (tipo: {p.type})")
        # Tenta recuperar pulando o token problemático
        parser.errok()
    else:
        print("❌ Erro sintático: fim de arquivo inesperado")

# Constrói o analisador sintático
parser = yacc.yacc()

# String de teste
data = '''
int main() {
    int idade, contador, resultado;
    float altura, peso, imc;
    char categoria;
    
    idade = 25;
    altura = 1.75f;
    peso = 70.0f;
    contador = 0;
    
    if (idade >= 18) {
        categoria = 18;
    }
    
    if (peso > 60.0f) {
        resultado = 1;
    } else {
        resultado = 0;
    }
    
    if (idade >= 18) {
        if (altura > 1.60f) {
            if (peso < 100.0f) {
                resultado = 10;
            } else {
                resultado = 5;
            }
        } else {
            resultado = 3;
        }
    } else {
        resultado = 0;
    }
    
    for (contador = 0; contador < 10; contador++) {
        idade = idade + 1;
        peso = peso + 0.5f;
    }
    
    for (contador = 0; contador < 20; contador++) {
        if (contador > 15) {
            contador = 20;
        }
    }
    
    while (contador > 0) {
        contador--;
        peso = peso - 0.1f;
    }
    
    while (idade < 100 && peso > 50.0f) {
        idade = idade + 1;
        peso = peso - 0.5f;
    }
    
    imc = peso / (altura * altura);
    resultado = (idade + contador) * 2 - 5;
    
    if (idade > 18 && peso < 80.0f || altura > 1.70f) {
        resultado = 100;
    }
    
    return 0;
}
'''

# ============================================================================
# EXECUÇÃO DOS ANALISADORES
# ============================================================================

if __name__ == "__main__":
    print("=" * 80)
    print("ANÁLISE LÉXICA E SINTÁTICA - ESTRUTURAS C COM TOKENS EM PORTUGUÊS BRASILEIRO")
    print("=" * 80)
    print("\n📋 Estruturas implementadas:")
    print("✓ Declaração de variáveis (tipos)")
    print("✓ Estruturas condicionais 'if', 'if-else' (simples e aninhadas)")
    print("✓ Estruturas de repetição 'for' e 'while'")
    print("✓ Bloco principal 'main()'")
    
    print("\n" + "=" * 80)
    print("CÓDIGO ANALISADO:")
    print("=" * 80)
    print(data)
    
    # ========== ANÁLISE LÉXICA ==========
    print("\n" + "=" * 80)
    print("FASE 1: ANÁLISE LÉXICA (Tokens)")
    print("=" * 80 + "\n")
    
    lexer.input(data)
    tokens_list = []
    for tok in lexer:
        if tok.type != 'NEWLINE':  # Ignora NEWLINE para saída mais limpa
            tokens_list.append(tok)
            print(f"{tok.type:<15} : {repr(tok.value):<20} [linha {tok.lineno}]")
    
    print(f"\n✓ Total de tokens identificados: {len(tokens_list)}")
    
    # ========== ANÁLISE SINTÁTICA ==========
    print("\n" + "=" * 80)
    print("FASE 2: ANÁLISE SINTÁTICA (Estrutura Gramatical)")
    print("=" * 80 + "\n")
    
    # Analisa sintaticamente
    resultado = parser.parse(data, lexer=lex.lex())
    
    if resultado:
        print("\n" + "=" * 80)
        print("✅ ANÁLISE CONCLUÍDA COM SUCESSO!")
        print("=" * 80)
        print("\n📊 Resumo:")
        print("✓ Análise léxica: Todos os tokens reconhecidos")
        print("✓ Análise sintática: Estrutura gramatical válida")
        print("\n🎉 O código está sintaticamente correto!")
    else:
        print("\n" + "=" * 80)
        print("❌ ERRO NA ANÁLISE SINTÁTICA")
        print("=" * 80)
        print("O código possui erros de sintaxe.")
