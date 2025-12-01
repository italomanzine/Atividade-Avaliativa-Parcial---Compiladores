import pytest
import sys
import os

# Adiciona o diretório src ao path para importar os módulos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'analisadores'))

# Importa o módulo que criamos
from ply import lex
import estruturas_pt_br

def test_palavras_reservadas():
    """Testa se todas as palavras reservadas são reconhecidas corretamente"""
    lexer = estruturas_pt_br.lexer
    
    # Teste de palavras reservadas
    palavras_teste = [
        ('se', 'SE'),
        ('senao', 'SENAO'),
        ('para', 'PARA'),
        ('enquanto', 'ENQUANTO'),
        ('faca', 'FACA'),
        ('inteiro', 'INTEIRO'),
        ('real', 'REAL'),
        ('texto', 'TEXTO'),
        ('logico', 'LOGICO'),
        ('verdadeiro', 'VERDADEIRO'),
        ('falso', 'FALSO'),
        ('principal', 'PRINCIPAL'),
        ('retorna', 'RETORNA'),
        ('var', 'VAR')
    ]
    
    for palavra, token_esperado in palavras_teste:
        lexer.input(palavra)
        token = next(lexer)
        assert token.type == token_esperado, f"Palavra '{palavra}' deveria gerar token '{token_esperado}', mas gerou '{token.type}'"

def test_identificadores():
    """Testa se identificadores são reconhecidos corretamente"""
    lexer = estruturas_pt_br.lexer
    
    identificadores = ['x', 'y', 'variavel', 'nome_completo', 'idade2', '_privado']
    
    for identificador in identificadores:
        lexer.input(identificador)
        token = next(lexer)
        assert token.type == 'ID', f"Identificador '{identificador}' deveria gerar token 'ID', mas gerou '{token.type}'"
        assert token.value == identificador

def test_numeros():
    """Testa se números inteiros e reais são reconhecidos"""
    lexer = estruturas_pt_br.lexer
    
    # Números inteiros
    numeros_inteiros = ['0', '123', '999']
    for numero in numeros_inteiros:
        lexer.input(numero)
        token = next(lexer)
        assert token.type == 'INTEGER', f"Número '{numero}' deveria gerar token 'INTEGER'"
        assert token.value == numero
    
    # Números reais
    numeros_reais = ['3.14', '0.5', '2.718']
    for numero in numeros_reais:
        lexer.input(numero)
        token = next(lexer)
        assert token.type == 'FLOAT', f"Número '{numero}' deveria gerar token 'FLOAT'"

def test_strings():
    """Testa se strings são reconhecidas corretamente"""
    lexer = estruturas_pt_br.lexer
    
    strings = ['"Hello"', '"João Silva"', '"123"', '""']
    
    for string in strings:
        lexer.input(string)
        token = next(lexer)
        assert token.type == 'STRING', f"String '{string}' deveria gerar token 'STRING'"
        assert token.value == string

def test_operadores():
    """Testa se operadores são reconhecidos corretamente"""
    lexer = estruturas_pt_br.lexer
    
    operadores = [
        ('=', 'EQUALS'),
        ('+', 'PLUS'),
        ('-', 'MINUS'),
        ('*', 'TIMES'),
        ('/', 'DIVIDE'),
        ('<', 'LT'),
        ('>', 'GT'),
        ('<=', 'LE'),
        ('>=', 'GE'),
        ('==', 'EQ'),
        ('!=', 'NE'),
        ('&&', 'AND'),
        ('||', 'OR'),
        ('!', 'NOT'),
        ('++', 'PLUSPLUS'),
        ('--', 'MINUSMINUS')
    ]
    
    for operador, token_esperado in operadores:
        lexer.input(operador)
        token = next(lexer)
        assert token.type == token_esperado, f"Operador '{operador}' deveria gerar token '{token_esperado}'"

def test_delimitadores():
    """Testa se delimitadores são reconhecidos corretamente"""
    lexer = estruturas_pt_br.lexer
    
    delimitadores = [
        ('(', 'LPAREN'),
        (')', 'RPAREN'),
        ('{', 'LBRACES'),
        ('}', 'RBRACES'),
        (';', 'SEMICOLON'),
        (',', 'COMMA')
    ]
    
    for delimitador, token_esperado in delimitadores:
        lexer.input(delimitador)
        token = next(lexer)
        assert token.type == token_esperado, f"Delimitador '{delimitador}' deveria gerar token '{token_esperado}'"

def test_declaracao_variaveis():
    """Testa análise de declaração de variáveis"""
    lexer = estruturas_pt_br.lexer
    
    codigo = "var inteiro x, y;"
    lexer.input(codigo)
    
    tokens_esperados = ['VAR', 'INTEIRO', 'ID', 'COMMA', 'ID', 'SEMICOLON']
    tokens_obtidos = []
    
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert tokens_obtidos == tokens_esperados, f"Tokens esperados: {tokens_esperados}, obtidos: {tokens_obtidos}"

def test_estrutura_condicional():
    """Testa análise de estrutura condicional"""
    lexer = estruturas_pt_br.lexer
    
    codigo = "se (x > y) { x = 0; } senao { y = 0; }"
    lexer.input(codigo)
    
    tokens_esperados = [
        'SE', 'LPAREN', 'ID', 'GT', 'ID', 'RPAREN', 'LBRACES',
        'ID', 'EQUALS', 'INTEGER', 'SEMICOLON', 'RBRACES',
        'SENAO', 'LBRACES', 'ID', 'EQUALS', 'INTEGER', 'SEMICOLON', 'RBRACES'
    ]
    tokens_obtidos = []
    
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert tokens_obtidos == tokens_esperados, f"Tokens esperados: {tokens_esperados}, obtidos: {tokens_obtidos}"

def test_estrutura_repeticao_para():
    """Testa análise de estrutura de repetição PARA"""
    lexer = estruturas_pt_br.lexer
    
    codigo = "para (i = 0; i < 10; i++) { x = x + 1; }"
    lexer.input(codigo)
    
    # Verifica se os tokens principais estão presentes
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert 'PARA' in tokens_obtidos
    assert 'PLUSPLUS' in tokens_obtidos

def test_estrutura_repeticao_enquanto():
    """Testa análise de estrutura de repetição ENQUANTO"""
    lexer = estruturas_pt_br.lexer
    
    codigo = "enquanto (x < 10) faca { x++; }"
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert 'ENQUANTO' in tokens_obtidos
    assert 'FACA' in tokens_obtidos

def test_funcao_principal():
    """Testa análise da função principal"""
    lexer = estruturas_pt_br.lexer
    
    codigo = "principal() { retorna 0; }"
    lexer.input(codigo)
    
    tokens_obtidos = []
    for token in lexer:
        tokens_obtidos.append(token.type)
    
    assert 'PRINCIPAL' in tokens_obtidos
    assert 'RETORNA' in tokens_obtidos

if __name__ == "__main__":
    # Executa os testes se o arquivo for executado diretamente
    print("Executando testes do analisador léxico...")
    
    try:
        test_palavras_reservadas()
        print("✓ Teste de palavras reservadas passou")
        
        test_identificadores()
        print("✓ Teste de identificadores passou")
        
        test_numeros()
        print("✓ Teste de números passou")
        
        test_strings()
        print("✓ Teste de strings passou")
        
        test_operadores()
        print("✓ Teste de operadores passou")
        
        test_delimitadores()
        print("✓ Teste de delimitadores passou")
        
        test_declaracao_variaveis()
        print("✓ Teste de declaração de variáveis passou")
        
        test_estrutura_condicional()
        print("✓ Teste de estrutura condicional passou")
        
        test_estrutura_repeticao_para()
        print("✓ Teste de estrutura de repetição PARA passou")
        
        test_estrutura_repeticao_enquanto()
        print("✓ Teste de estrutura de repetição ENQUANTO passou")
        
        test_funcao_principal()
        print("✓ Teste de função principal passou")
        
        print("\n🎉 Todos os testes passaram com sucesso!")
        
    except AssertionError as e:
        print(f"❌ Teste falhou: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
