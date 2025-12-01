#!/usr/bin/env python3
# Script para testar o analisador léxico com um arquivo de exemplo

import sys
import os

# Adiciona o diretório dos analisadores ao path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'analisadores'))

from ply import *
import estruturas_pt_br

def analisar_arquivo(nome_arquivo):
    """Analisa um arquivo de código em Português Brasileiro"""
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            codigo = arquivo.read()
        
        print(f"=== ANÁLISE LÉXICA DO ARQUIVO: {nome_arquivo} ===\n")
        print("Código analisado:")
        print(codigo)
        print("\n" + "="*60)
        print("TOKENS IDENTIFICADOS:")
        print("="*60)
        
        # Cria um novo lexer para este arquivo
        lexer = estruturas_pt_br.lexer
        lexer.input(codigo)
        
        # Contadores para estatísticas
        total_tokens = 0
        tipos_tokens = {}
        tokens_por_linha = {}
        
        for token in lexer:
            total_tokens += 1
            
            # Conta tipos de tokens
            if token.type in tipos_tokens:
                tipos_tokens[token.type] += 1
            else:
                tipos_tokens[token.type] = 1
            
            # Conta tokens por linha
            if token.lineno in tokens_por_linha:
                tokens_por_linha[token.lineno] += 1
            else:
                tokens_por_linha[token.lineno] = 1
            
            # Exibe o token formatado
            print(f"{token.type:<15} : {repr(token.value):<25} [linha {token.lineno:>3}]")
        
        # Exibe estatísticas
        print("\n" + "="*60)
        print("ESTATÍSTICAS DA ANÁLISE:")
        print("="*60)
        print(f"Total de tokens: {total_tokens}")
        print(f"Linhas analisadas: {max(tokens_por_linha.keys()) if tokens_por_linha else 0}")
        print(f"Tipos de tokens únicos: {len(tipos_tokens)}")
        
        print("\n--- Frequência dos Tokens ---")
        for tipo, count in sorted(tipos_tokens.items(), key=lambda x: x[1], reverse=True):
            print(f"{tipo:<15} : {count:>3} ocorrências")
        
        # Verifica se todas as estruturas solicitadas estão presentes
        print("\n--- Verificação das Estruturas Solicitadas ---")
        estruturas_requeridas = {
            'Declaração de variáveis': ['VAR', 'INTEIRO', 'REAL', 'TEXTO', 'LOGICO'],
            'Estruturas condicionais': ['SE', 'SENAO'],
            'Estruturas de repetição': ['PARA', 'ENQUANTO', 'FACA'],
            'Função principal': ['PRINCIPAL'],
            'Comando retorna': ['RETORNA']
        }
        
        for categoria, tokens_necessarios in estruturas_requeridas.items():
            encontrados = [token for token in tokens_necessarios if token in tipos_tokens]
            if encontrados:
                print(f"✓ {categoria}: {', '.join(encontrados)}")
            else:
                print(f"✗ {categoria}: Não encontrada")
                
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo '{nome_arquivo}' não encontrado.")
    except Exception as e:
        print(f"❌ Erro durante a análise: {e}")

if __name__ == "__main__":
    # Testa o arquivo de exemplo
    caminho_exemplo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'examples', 'ptbr', 'exemplo_completo.ptbr')
    analisar_arquivo(caminho_exemplo)
    
    print("\n" + "="*60)
    print("ANÁLISE CONCLUÍDA!")
    print("="*60)
