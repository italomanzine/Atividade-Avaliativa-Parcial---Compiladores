# ATIVIDADE PRÁTICA - Analisador Léxico para Linguagem em Português Brasileiro

from ply import *

# Palavras reservadas em português brasileiro <palavra>:<TOKEN>
reserved = {
    # Estruturas condicionais
    'se' : 'SE',
    'senao' : 'SENAO',
    
    # Estruturas de repetição
    'para' : 'PARA',
    'enquanto' : 'ENQUANTO',
    'faca' : 'FACA',
    
    # Tipos de dados
    'inteiro' : 'INTEIRO',
    'real' : 'REAL',
    'texto' : 'TEXTO',
    'logico' : 'LOGICO',
    
    # Valores lógicos
    'verdadeiro' : 'VERDADEIRO',
    'falso' : 'FALSO',
    
    # Função principal
    'principal' : 'PRINCIPAL',
    
    # Palavras auxiliares
    'retorna' : 'RETORNA',
    'var' : 'VAR',
}

# Demais TOKENS
tokens = [
    'EQUALS', 'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'POWER',
    'LPAREN', 'RPAREN', 'LT', 'LE', 'GT', 'GE', 'NE', 'EQ',
    'COMMA', 'SEMI', 'INTEGER', 'FLOAT', 'STRING',
    'ID', 'NEWLINE', 'SEMICOLON', 'RBRACES', 'LBRACES',
    'AND', 'OR', 'NOT', 'PLUSPLUS', 'MINUSMINUS'
] + list(reserved.values())

t_ignore = ' \t'

def t_COMMENT(t):
    r'//.*'
    pass    # Comentários são ignorados

# Definição de Identificador com expressão regular
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reserved.get(t.value,'ID')    # Check for reserved words
    return t

# Operadores de atribuição e aritméticos
t_EQUALS = r'='
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_POWER = r'\^'
t_DIVIDE = r'/'
t_PLUSPLUS = r'\+\+'
t_MINUSMINUS = r'--'

# Parênteses e chaves
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_RBRACES = r'\}'
t_LBRACES = r'\{'

# Ponto e vírgula
t_SEMICOLON = r';'

# Operadores de comparação
t_LE = r'<='
t_GE = r'>='
t_LT = r'<'
t_GT = r'>'
t_EQ = r'=='
t_NE = r'!='

# Operadores lógicos
t_AND = r'&&'
t_OR = r'\|\|'
t_NOT = r'!'

# Vírgula e ponto e vírgula
t_COMMA = r','
t_SEMI = r';'

# Números inteiros
t_INTEGER = r'\d+'

# Números reais (float)
t_FLOAT = r'((\d*\.\d+)(E[\+-]?\d+)?|([1-9]\d*E[\+-]?\d+))'

# Strings
t_STRING = r'\".*?\"'

def t_NEWLINE(t):
    r'\n'
    t.lexer.lineno += 1
    return t

def t_error(t):
    print("Caractere ilegal '%s'" % t.value[0])
    t.lexer.skip(1)

# Constroi o analisador léxico
lexer = lex.lex()

# String de teste com todas as estruturas solicitadas
data = '''
principal() {
    // Declaração de variáveis
    var inteiro x, y, i;
    var real media, resultado;
    var texto nome, sobrenome;
    var logico ativo, concluido;
    
    // Inicialização de variáveis
    x = 10;
    y = 5;
    ativo = verdadeiro;
    concluido = falso;
    nome = "João";
    sobrenome = "Silva";
    
    // Estrutura condicional SE
    se (x > y) {
        media = (x + y) / 2.0;
        resultado = media * 1.5;
    } senao {
        media = 0.0;
        resultado = -1.0;
    }
    
    // Estrutura de repetição PARA
    para (i = 0; i < 10; i++) {
        x = x + i;
        se (x > 50) {
            x = 50;
        }
    }
    
    // Estrutura de repetição ENQUANTO
    enquanto (y < x && ativo == verdadeiro) faca {
        y = y * 2;
        se (y > 100) {
            y = 100;
            ativo = falso;
        }
    }
    
    // Estrutura condicional aninhada
    se (ativo == verdadeiro) {
        se (resultado > 0) {
            concluido = verdadeiro;
        } senao {
            concluido = falso;
        }
    }
    
    retorna 0;
}
'''

# string de teste como entrada do analisador léxico
lexer.input(data)

# Tokenização
print("=== ANÁLISE LÉXICA - LINGUAGEM EM PORTUGUÊS BRASILEIRO ===\n")
print("Código analisado:")
print(data)
print("\n=== TOKENS IDENTIFICADOS ===\n")

for tok in lexer:
    print(f"{tok.type:<15} : {repr(tok.value):<20} [linha {tok.lineno}]")
