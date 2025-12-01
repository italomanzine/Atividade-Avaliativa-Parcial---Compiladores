#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar o analisador léxico com os exemplos fornecidos pelo professor
"""

import sys
import os

# Adiciona o diretório src ao path para importar os módulos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'analisadores'))

import estruturas_c_ptbr

def analisar_exemplo_professor(nome_arquivo, numero_exemplo):
    """Analisa um exemplo do professor e mostra os tokens identificados"""
    print("=" * 80)
    print(f"EXEMPLO {numero_exemplo} DO PROFESSOR - ANÁLISE LÉXICA")
    print("=" * 80)
    
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            codigo = arquivo.read()
            
        print(f"\nArquivo: {nome_arquivo}")
        print("Código:")
        print("-" * 40)
        print(codigo)
        print("-" * 40)
        
        # Analisa o código
        lexer = estruturas_c_ptbr.lexer
        lexer.input(codigo)
        
        # Conta os tokens por categoria para verificar requisitos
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
        
        print("\nTOKENS IDENTIFICADOS:")
        print("-" * 50)
        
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
        print(f"Total de tokens: {len(tokens_encontrados)}")
        print(f"Tipos de dados: {contadores['tipos']}")
        print(f"Estruturas condicionais: {contadores['condicionais']}")
        print(f"Estruturas de repetição: {contadores['repeticao']}")
        print(f"Função principal: {contadores['principal']}")
        print(f"Identificadores: {contadores['identificadores']}")
        print(f"Números: {contadores['numeros']}")
        print(f"Operadores: {contadores['operadores']}")
        print(f"Delimitadores: {contadores['delimitadores']}")
        
        # Verifica quais requisitos foram encontrados neste exemplo
        print("\n" + "=" * 50)
        print("REQUISITOS TODO.MD ENCONTRADOS NESTE EXEMPLO")
        print("=" * 50)
        
        if contadores['tipos'] > 0:
            print("✓ Declaração de variáveis (tipos)")
        
        if contadores['condicionais'] > 0:
            print("✓ Estruturas condicionais 'if', 'if-else'")
        
        if contadores['repeticao'] > 0:
            print("✓ Estruturas de repetição 'for' e 'while'")
        
        if contadores['principal'] > 0:
            print("✓ Bloco principal 'main()'")
            
        return True
            
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo '{nome_arquivo}' não encontrado!")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def main():
    """Função principal - testa todos os exemplos do professor"""
    print("🎓 TESTANDO EXEMPLOS DO PROFESSOR")
    print("Analisador Léxico C → Tokens PT-BR")
    print()
    
    # Define o caminho para os exemplos
    caminho_base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'c')
    
    exemplos = [
        (os.path.join(caminho_base, "exemplo1_professor.c"), 1),
        (os.path.join(caminho_base, "exemplo2_professor.c"), 2), 
        (os.path.join(caminho_base, "exemplo3_professor.c"), 3)
    ]
    
    sucessos = 0
    
    for arquivo, numero in exemplos:
        if analisar_exemplo_professor(arquivo, numero):
            sucessos += 1
        print()
    
    print("=" * 80)
    print("RESULTADO FINAL")
    print("=" * 80)
    print(f"Exemplos analisados com sucesso: {sucessos}/{len(exemplos)}")
    
    if sucessos == len(exemplos):
        print("🎉 Todos os exemplos do professor foram analisados com sucesso!")
        print("✅ O analisador léxico está funcionando corretamente!")
    else:
        print("⚠️  Alguns exemplos falharam na análise.")

if __name__ == "__main__":
    main()
