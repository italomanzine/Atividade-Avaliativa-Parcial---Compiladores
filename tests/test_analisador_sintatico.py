#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Testes para o Analisador Sintático
Testa as regras gramaticais implementadas
"""

import pytest
import sys
import os

# Adiciona o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'analisadores'))

from ply import lex, yacc
import estruturas_c_ptbr

def analisar_codigo(codigo):
    """Função auxiliar para analisar um código"""
    # Cria novo lexer para cada teste
    lexer = lex.lex(module=estruturas_c_ptbr)
    # Usa o parser global
    parser = estruturas_c_ptbr.parser
    try:
        resultado = parser.parse(codigo, lexer=lexer, debug=False)
        return resultado is not None
    except:
        return False

def test_declaracao_variavel_simples():
    """Testa declaração simples de variável"""
    codigo = """
int main() {
    int x;
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer declaração simples de variável"

def test_declaracao_variavel_multipla():
    """Testa declaração múltipla de variáveis"""
    codigo = """
int main() {
    int x, y, z;
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer declaração múltipla de variáveis"

def test_declaracao_variaveis_tipos_diferentes():
    """Testa declaração de variáveis de tipos diferentes"""
    codigo = """
int main() {
    int idade;
    float altura;
    char nome;
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer tipos diferentes de variáveis"

def test_estrutura_if_simples():
    """Testa estrutura condicional if simples"""
    codigo = """
int main() {
    int x;
    x = 10;
    if (x > 5) {
        x = 20;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer estrutura if simples"

def test_estrutura_if_else():
    """Testa estrutura condicional if-else"""
    codigo = """
int main() {
    int x;
    x = 10;
    if (x > 5) {
        x = 20;
    } else {
        x = 5;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer estrutura if-else"

def test_estrutura_if_aninhada():
    """Testa estrutura condicional if aninhada"""
    codigo = """
int main() {
    int x, y;
    x = 10;
    y = 5;
    if (x > 5) {
        if (y > 3) {
            x = 20;
        } else {
            x = 15;
        }
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer estrutura if aninhada"

def test_estrutura_for():
    """Testa estrutura de repetição for"""
    codigo = """
int main() {
    int i;
    for (i = 0; i < 10; i++) {
        i = i + 1;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer estrutura for"

def test_estrutura_while():
    """Testa estrutura de repetição while"""
    codigo = """
int main() {
    int x;
    x = 10;
    while (x > 0) {
        x = x - 1;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer estrutura while"

def test_for_com_if_dentro():
    """Testa estrutura for com if dentro"""
    codigo = """
int main() {
    int i;
    for (i = 0; i < 10; i++) {
        if (i > 5) {
            i = 10;
        }
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer for com if dentro"

def test_while_com_incremento():
    """Testa while com operador de incremento"""
    codigo = """
int main() {
    int x;
    x = 0;
    while (x < 10) {
        x++;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer while com incremento"

def test_programa_completo():
    """Testa programa completo com todas as estruturas"""
    codigo = """
int main() {
    int idade, contador;
    float altura;
    
    idade = 25;
    altura = 1.75f;
    
    if (idade >= 18) {
        altura = altura + 0.5f;
    } else {
        altura = altura - 0.5f;
    }
    
    for (contador = 0; contador < 10; contador++) {
        idade = idade + 1;
    }
    
    while (contador > 0) {
        contador--;
    }
    
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer programa completo"

def test_expressoes_aritmeticas():
    """Testa expressões aritméticas complexas"""
    codigo = """
int main() {
    int x, y, z;
    x = 10;
    y = 5;
    z = x + y * 2 - 3;
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer expressões aritméticas"

def test_expressoes_relacionais():
    """Testa expressões relacionais"""
    codigo = """
int main() {
    int x, y;
    x = 10;
    y = 5;
    if (x > y) {
        x = x + 1;
    }
    if (x == 11) {
        y = y + 1;
    }
    if (x != y) {
        x = 0;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer expressões relacionais"

def test_expressoes_logicas():
    """Testa expressões lógicas"""
    codigo = """
int main() {
    int x, y;
    x = 10;
    y = 5;
    if (x > 5 && y < 10) {
        x = 0;
    }
    if (x == 0 || y == 5) {
        y = 0;
    }
    return 0;
}
"""
    assert analisar_codigo(codigo), "Deve reconhecer expressões lógicas"

if __name__ == "__main__":
    print("=" * 80)
    print("TESTES DO ANALISADOR SINTÁTICO")
    print("=" * 80)
    print()
    
    testes = [
        ("Declaração simples de variável", test_declaracao_variavel_simples),
        ("Declaração múltipla de variáveis", test_declaracao_variavel_multipla),
        ("Declaração de tipos diferentes", test_declaracao_variaveis_tipos_diferentes),
        ("Estrutura if simples", test_estrutura_if_simples),
        ("Estrutura if-else", test_estrutura_if_else),
        ("Estrutura if aninhada", test_estrutura_if_aninhada),
        ("Estrutura for", test_estrutura_for),
        ("Estrutura while", test_estrutura_while),
        ("For com if dentro", test_for_com_if_dentro),
        ("While com incremento", test_while_com_incremento),
        ("Programa completo", test_programa_completo),
        ("Expressões aritméticas", test_expressoes_aritmeticas),
        ("Expressões relacionais", test_expressoes_relacionais),
        ("Expressões lógicas", test_expressoes_logicas),
    ]
    
    sucessos = 0
    total = len(testes)
    
    for nome, teste in testes:
        try:
            teste()
            print(f"✓ {nome}")
            sucessos += 1
        except AssertionError as e:
            print(f"❌ {nome}: {e}")
        except Exception as e:
            print(f"❌ {nome}: Erro inesperado - {e}")
    
    print()
    print("=" * 80)
    print(f"RESULTADO: {sucessos}/{total} testes passaram")
    print("=" * 80)
    
    if sucessos == total:
        print("\n🎉 Todos os testes passaram com sucesso!")
    else:
        print(f"\n⚠️  {total - sucessos} teste(s) falharam")

