import pytest
import sys
import os

# Adiciona o diretório src ao path para importar os módulos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'analisadores'))

# Importa o módulo que criamos
from ply import lex
import estruturas_c_ptbr

def test_palavras_reservadas_condicionais():
    """Testa estruturas condicionais 'if', 'if-else' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    # Teste de estruturas condicionais
    palavras_teste = [
        ('if', 'SE'),
        ('else', 'SENAO'),
    ]
    
    for palavra, token_esperado in palavras_teste:
        lexer.input(palavra)
        token = next(lexer)
        assert token.type == token_esperado, f"Palavra '{palavra}' deveria gerar token '{token_esperado}', mas gerou '{token.type}'"

def test_palavras_reservadas_repeticao():
    """Testa estruturas de repetição 'for' e 'while' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    # Teste de estruturas de repetição
    palavras_teste = [
        ('for', 'PARA'),
        ('while', 'ENQUANTO'),
    ]
    
    for palavra, token_esperado in palavras_teste:
        lexer.input(palavra)
        token = next(lexer)
        assert token.type == token_esperado, f"Palavra '{palavra}' deveria gerar token '{token_esperado}', mas gerou '{token.type}'"

def test_tipos_dados():
    """Testa declaração de variáveis (tipos) (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    # Tipos de dados básicos conforme requisito
    tipos_teste = [
        ('int', 'INTEIRO'),
        ('float', 'REAL'),
        ('char', 'CARACTERE'),
    ]
    
    for tipo, token_esperado in tipos_teste:
        lexer.input(tipo)
        token = next(lexer)
        assert token.type == token_esperado, f"Tipo '{tipo}' deveria gerar token '{token_esperado}', mas gerou '{token.type}'"

def test_funcao_principal():
    """Testa bloco principal 'main()' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    lexer.input('main')
    token = next(lexer)
    assert token.type == 'PRINCIPAL', f"'main' deveria gerar token 'PRINCIPAL', mas gerou '{token.type}'"

def test_identificadores():
    """Testa se identificadores são reconhecidos corretamente"""
    lexer = estruturas_c_ptbr.lexer
    
    identificadores = ['idade', 'contador', 'altura', 'peso', 'nome']
    
    for identificador in identificadores:
        lexer.input(identificador)
        token = next(lexer)
        assert token.type == 'ID', f"Identificador '{identificador}' deveria gerar token 'ID', mas gerou '{token.type}'"
        assert token.value == identificador

def test_numeros_inteiros():
    """Testa se números inteiros são reconhecidos"""
    lexer = estruturas_c_ptbr.lexer
    
    numeros_decimais = ['0', '18', '25', '30']
    for numero in numeros_decimais:
        lexer.input(numero)
        token = next(lexer)
        assert token.type == 'INTEGER', f"Número '{numero}' deveria gerar token 'INTEGER'"

def test_numeros_ponto_flutuante():
    """Testa se números de ponto flutuante são reconhecidos"""
    lexer = estruturas_c_ptbr.lexer
    
    numeros_reais = ['1.75f', '70.0f', '0.1f']
    
    for numero in numeros_reais:
        lexer.input(numero)
        token = next(lexer)
        assert token.type == 'FLOAT', f"Número '{numero}' deveria gerar token 'FLOAT'"

def test_strings():
    """Testa se strings são reconhecidas corretamente"""
    lexer = estruturas_c_ptbr.lexer
    
    strings = ['"Hello"', '"World"', '""']
    for string in strings:
        lexer.input(string)
        token = next(lexer)
        assert token.type == 'STRING', f"String '{string}' deveria gerar token 'STRING'"

def test_operadores_basicos():
    """Testa operadores básicos necessários"""
    lexer = estruturas_c_ptbr.lexer
    
    operadores = [
        ('+', 'PLUS'),
        ('-', 'MINUS'),
        ('*', 'TIMES'),
        ('/', 'DIVIDE'),
        ('=', 'EQUALS'),
        ('<', 'LT'),
        ('>', 'GT'),
        ('<=', 'LE'),
        ('>=', 'GE'),
        ('==', 'EQ'),
        ('!=', 'NE'),
        ('++', 'PLUSPLUS'),
        ('--', 'MINUSMINUS'),
    ]
    
    for operador, token_esperado in operadores:
        lexer.input(operador)
        token = next(lexer)
        assert token.type == token_esperado, f"Operador '{operador}' deveria gerar token '{token_esperado}'"

def test_delimitadores():
    """Testa delimitadores necessários"""
    lexer = estruturas_c_ptbr.lexer
    
    delimitadores = [
        ('(', 'LPAREN'),
        (')', 'RPAREN'),
        ('{', 'LBRACES'),
        ('}', 'RBRACES'),
        (';', 'SEMICOLON'),
        (',', 'COMMA'),
    ]
    
    for delimitador, token_esperado in delimitadores:
        lexer.input(delimitador)
        token = next(lexer)
        assert token.type == token_esperado, f"Delimitador '{delimitador}' deveria gerar token '{token_esperado}'"

def test_declaracao_variaveis_c():
    """Testa análise de declaração de variáveis em C (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    codigo = "int idade, contador;"
    lexer.input(codigo)
    
    tokens_esperados = ['INTEIRO', 'ID', 'COMMA', 'ID', 'SEMICOLON']
    tokens_obtidos = []
    
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert tokens_obtidos == tokens_esperados, f"Tokens esperados: {tokens_esperados}, obtidos: {tokens_obtidos}"

def test_estrutura_condicional_if_else():
    """Testa estruturas condicionais 'if', 'if-else' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    codigo = "if (idade >= 18) { peso = 70.0f; } else { peso = 60.0f; }"
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    # Verifica se contém os tokens principais das estruturas condicionais
    assert 'SE' in tokens_obtidos, "Token 'SE' não encontrado na estrutura condicional"
    assert 'SENAO' in tokens_obtidos, "Token 'SENAO' não encontrado na estrutura condicional"

def test_estrutura_repeticao_for():
    """Testa estrutura de repetição 'for' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    codigo = "for (contador = 0; contador < 10; contador++) { idade = idade + 1; }"
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert 'PARA' in tokens_obtidos, "Token 'PARA' não encontrado na estrutura for"
    assert 'PLUSPLUS' in tokens_obtidos, "Token 'PLUSPLUS' não encontrado na estrutura for"

def test_estrutura_repeticao_while():
    """Testa estrutura de repetição 'while' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    codigo = "while (contador > 0) { contador--; }"
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert 'ENQUANTO' in tokens_obtidos, "Token 'ENQUANTO' não encontrado na estrutura while"

def test_bloco_principal_main():
    """Testa bloco principal 'main()' (requisito TODO.md)"""
    lexer = estruturas_c_ptbr.lexer
    
    codigo = "int main() { return 0; }"
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert 'INTEIRO' in tokens_obtidos, "Token 'INTEIRO' não encontrado no bloco principal"
    assert 'PRINCIPAL' in tokens_obtidos, "Token 'PRINCIPAL' não encontrado no bloco principal"
    assert 'RETORNA' in tokens_obtidos, "Token 'RETORNA' não encontrado no bloco principal"

def test_exemplo1_professor():
    """Testa o Exemplo 1 do professor - estruturas condicionais aninhadas"""
    lexer = estruturas_c_ptbr.lexer
    
    caminho_exemplo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'c', 'exemplo1_professor.c')
    with open(caminho_exemplo, 'r') as arquivo:
        codigo = arquivo.read()
    
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        if token.type != 'NEWLINE':
            tokens_obtidos.append(token.type)
    
    # Verifica se contém os tokens esperados
    assert 'INTEIRO' in tokens_obtidos, "Exemplo 1: Token 'INTEIRO' não encontrado"
    assert 'PRINCIPAL' in tokens_obtidos, "Exemplo 1: Token 'PRINCIPAL' não encontrado"
    assert 'SE' in tokens_obtidos, "Exemplo 1: Token 'SE' não encontrado"
    assert 'SENAO' in tokens_obtidos, "Exemplo 1: Token 'SENAO' não encontrado"
    assert 'LT' in tokens_obtidos, "Exemplo 1: Token 'LT' não encontrado"
    assert 'LE' in tokens_obtidos, "Exemplo 1: Token 'LE' não encontrado"

def test_exemplo2_professor():
    """Testa o Exemplo 2 do professor - estrutura de repetição while"""
    lexer = estruturas_c_ptbr.lexer
    
    caminho_exemplo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'c', 'exemplo2_professor.c')
    with open(caminho_exemplo, 'r') as arquivo:
        codigo = arquivo.read()
    
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        if token.type != 'NEWLINE':
            tokens_obtidos.append(token.type)
    
    # Verifica se contém os tokens esperados
    assert 'INTEIRO' in tokens_obtidos, "Exemplo 2: Token 'INTEIRO' não encontrado"
    assert 'PRINCIPAL' in tokens_obtidos, "Exemplo 2: Token 'PRINCIPAL' não encontrado"
    assert 'ENQUANTO' in tokens_obtidos, "Exemplo 2: Token 'ENQUANTO' não encontrado"
    assert 'LE' in tokens_obtidos, "Exemplo 2: Token 'LE' não encontrado"
    assert 'PLUS' in tokens_obtidos, "Exemplo 2: Token 'PLUS' não encontrado"

def test_exemplo3_professor():
    """Testa o Exemplo 3 do professor - estruturas condicionais aninhadas (igual ao exemplo 1)"""
    lexer = estruturas_c_ptbr.lexer
    
    caminho_exemplo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'c', 'exemplo3_professor.c')
    with open(caminho_exemplo, 'r') as arquivo:
        codigo = arquivo.read()
    
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        if token.type != 'NEWLINE':
            tokens_obtidos.append(token.type)
    
    # Verifica se contém os tokens esperados
    assert 'INTEIRO' in tokens_obtidos, "Exemplo 3: Token 'INTEIRO' não encontrado"
    assert 'PRINCIPAL' in tokens_obtidos, "Exemplo 3: Token 'PRINCIPAL' não encontrado"
    assert 'SE' in tokens_obtidos, "Exemplo 3: Token 'SE' não encontrado"
    assert 'SENAO' in tokens_obtidos, "Exemplo 3: Token 'SENAO' não encontrado"

if __name__ == "__main__":
    # Executa os testes se o arquivo for executado diretamente
    print("Executando testes do analisador léxico - Estruturas C com tokens PT-BR...")
    print("Testando APENAS os requisitos do TODO.md:")
    print("✓ Declaração de variáveis (tipos)")
    print("✓ Estruturas condicionais 'if', 'if-else'")
    print("✓ Estruturas de repetição 'for' e 'while'")
    print("✓ Bloco principal 'main()'")
    print()
    
    try:
        test_palavras_reservadas_condicionais()
        print("✓ Teste de estruturas condicionais passou")
        
        test_palavras_reservadas_repeticao()
        print("✓ Teste de estruturas de repetição passou")
        
        test_tipos_dados()
        print("✓ Teste de tipos de dados passou")
        
        test_funcao_principal()
        print("✓ Teste de função principal passou")
        
        test_identificadores()
        print("✓ Teste de identificadores passou")
        
        test_numeros_inteiros()
        print("✓ Teste de números inteiros passou")
        
        test_numeros_ponto_flutuante()
        print("✓ Teste de números de ponto flutuante passou")
        
        test_strings()
        print("✓ Teste de strings passou")
        
        test_operadores_basicos()
        print("✓ Teste de operadores básicos passou")
        
        test_delimitadores()
        print("✓ Teste de delimitadores passou")
        
        test_declaracao_variaveis_c()
        print("✓ Teste de declaração de variáveis C passou")
        
        test_estrutura_condicional_if_else()
        print("✓ Teste de estrutura condicional if-else passou")
        
        test_estrutura_repeticao_for()
        print("✓ Teste de estrutura de repetição FOR passou")
        
        test_estrutura_repeticao_while()
        print("✓ Teste de estrutura de repetição WHILE passou")
        
        test_bloco_principal_main()
        print("✓ Teste de bloco principal main() passou")
        
        test_exemplo1_professor()
        print("✓ Teste do Exemplo 1 do professor passou")
        
        test_exemplo2_professor()
        print("✓ Teste do Exemplo 2 do professor passou")
        
        test_exemplo3_professor()
        print("✓ Teste do Exemplo 3 do professor passou")
        
        print("\n🎉 Todos os 18 testes passaram com sucesso!")
        print("📋 Todos os requisitos do TODO.md foram implementados e testados!")
        print("🎓 Todos os exemplos do professor foram validados!")
        
    except AssertionError as e:
        print(f"❌ Teste falhou: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
