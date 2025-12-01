#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar o analisador léxico com o exemplo simples
que demonstra apenas os requisitos do TODO.md
"""

import sys
import os

# Adiciona o diretório dos analisadores ao path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'analisadores'))

import estruturas_c_ptbr

def analisar_arquivo(nome_arquivo):
    """Analisa um arquivo C e mostra os tokens identificados"""
    print("=" * 80)
    print("ANÁLISE LÉXICA - EXEMPLO SIMPLES CONFORME TODO.MD")
    print("=" * 80)
    
    print("\nRequisitos implementados:")
    print("✓ 1. Declaração de variáveis (tipos): int, float, char")
    print("✓ 2. Estruturas condicionais: 'if', 'if-else'")
    print("✓ 3. Estruturas de repetição: 'for' e 'while'")
    print("✓ 4. Bloco principal: 'main()'")
    
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            codigo = arquivo.read()
            
        print(f"\nArquivo analisado: {nome_arquivo}")
        print("=" * 40)
        print(codigo)
        print("=" * 40)
        
        # Analisa o código
        lexer = estruturas_c_ptbr.lexer
        lexer.input(codigo)
        
        print("\nTOKENS IDENTIFICADOS:")
        print("-" * 50)
        
        # Conta os tokens por categoria
        contadores = {
            'tipos': 0,
            'condicionais': 0,
            'repeticao': 0,
            'principal': 0,
            'identificadores': 0,
            'numeros': 0,
            'operadores': 0,
            'delimitadores': 0
        }
        
        tokens_encontrados = []
        
        for token in lexer:
            if token.type == 'NEWLINE':
                continue
                
            tokens_encontrados.append(token)
            
            # Categoriza os tokens
            if token.type in ['INTEIRO', 'REAL', 'CARACTERE']:
                contadores['tipos'] += 1
            elif token.type in ['SE', 'SENAO']:
                contadores['condicionais'] += 1
            elif token.type in ['PARA', 'ENQUANTO']:
                contadores['repeticao'] += 1
            elif token.type == 'PRINCIPAL':
                contadores['principal'] += 1
            elif token.type == 'ID':
                contadores['identificadores'] += 1
            elif token.type in ['INTEGER', 'FLOAT']:
                contadores['numeros'] += 1
            elif token.type in ['PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'EQUALS', 'LT', 'GT', 'LE', 'GE', 'EQ', 'NE', 'PLUSPLUS', 'MINUSMINUS']:
                contadores['operadores'] += 1
            elif token.type in ['LPAREN', 'RPAREN', 'LBRACES', 'RBRACES', 'SEMICOLON', 'COMMA']:
                contadores['delimitadores'] += 1
            
            print(f"{token.type:15} : '{token.value}' [linha {token.lineno}]")
        
        print("\n" + "=" * 50)
        print("RESUMO DA ANÁLISE")
        print("=" * 50)
        print(f"Total de tokens analisados: {len(tokens_encontrados)}")
        print(f"Tipos de dados encontrados: {contadores['tipos']}")
        print(f"Estruturas condicionais encontradas: {contadores['condicionais']}")
        print(f"Estruturas de repetição encontradas: {contadores['repeticao']}")
        print(f"Função principal encontrada: {contadores['principal']}")
        print(f"Identificadores encontrados: {contadores['identificadores']}")
        print(f"Números encontrados: {contadores['numeros']}")
        print(f"Operadores encontrados: {contadores['operadores']}")
        print(f"Delimitadores encontrados: {contadores['delimitadores']}")
        
        # Verifica se todos os requisitos foram atendidos
        requisitos_ok = True
        print("\n" + "=" * 50)
        print("VERIFICAÇÃO DOS REQUISITOS TODO.MD")
        print("=" * 50)
        
        if contadores['tipos'] > 0:
            print("✓ REQUISITO 1: Declaração de variáveis (tipos) - ATENDIDO")
        else:
            print("❌ REQUISITO 1: Declaração de variáveis (tipos) - NÃO ATENDIDO")
            requisitos_ok = False
        
        if contadores['condicionais'] > 0:
            print("✓ REQUISITO 2: Estruturas condicionais 'if', 'if-else' - ATENDIDO")
        else:
            print("❌ REQUISITO 2: Estruturas condicionais 'if', 'if-else' - NÃO ATENDIDO")
            requisitos_ok = False
        
        if contadores['repeticao'] > 0:
            print("✓ REQUISITO 3: Estruturas de repetição 'for' e 'while' - ATENDIDO")
        else:
            print("❌ REQUISITO 3: Estruturas de repetição 'for' e 'while' - NÃO ATENDIDO")
            requisitos_ok = False
        
        if contadores['principal'] > 0:
            print("✓ REQUISITO 4: Bloco principal 'main()' - ATENDIDO")
        else:
            print("❌ REQUISITO 4: Bloco principal 'main()' - NÃO ATENDIDO")
            requisitos_ok = False
        
        if requisitos_ok:
            print("\n🎉 SUCESSO: Todos os requisitos do TODO.md foram atendidos!")
        else:
            print("\n❌ ATENÇÃO: Alguns requisitos do TODO.md não foram atendidos!")
            
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo '{nome_arquivo}' não encontrado!")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")

if __name__ == "__main__":
    # Testa com o exemplo simples
    caminho_exemplo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'examples', 'c', 'exemplo_simples_c.c')
    analisar_arquivo(caminho_exemplo)
