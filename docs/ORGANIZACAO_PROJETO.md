# 📂 Organização do Projeto

## Visão Geral

Este documento descreve a estrutura organizada do projeto de Análise Léxica, seguindo as melhores práticas de organização de projetos Python.

## 🎯 Arquivo Principal

**`src/analisadores/estruturas_c_ptbr.py`** - Este é o analisador léxico principal que implementa todos os requisitos da atividade. Os demais arquivos são apenas suporte (testes, exemplos e documentação).

## 🎯 Objetivos da Reorganização

1. **Separação de responsabilidades**: Código fonte, testes, exemplos e documentação em diretórios distintos
2. **Facilitar manutenção**: Estrutura clara e intuitiva
3. **Melhorar escalabilidade**: Fácil adicionar novos componentes
4. **Seguir padrões**: Conformidade com convenções Python

## 📁 Estrutura Detalhada

```
Análise Léxica - Atividade Avaliativa Parcial/
│
├── src/                         # Código fonte principal
│   ├── __init__.py             # Torna src um pacote Python
│   │
│   ├── analisadores/            # Módulos de análise léxica
│   │   ├── __init__.py
│   │   ├── estruturas_c_ptbr.py    # Analisador C → Tokens PT-BR (PRINCIPAL)
│   │   ├── estruturas_pt_br.py     # Analisador em português puro
│   │   └── estruturas_c.py         # Analisador C original
│   │
│   └── utils/                   # Scripts utilitários
│       ├── __init__.py
│       ├── analisar_exemplo.py         # Analisa arquivos .ptbr
│       ├── analisar_exemplo_simples.py # Analisa exemplo_simples_c.c
│       └── executar_todos_testes.py    # Script mestre de testes
│
├── tests/                       # Testes automatizados
│   ├── __init__.py
│   ├── test_estruturas_c_ptbr.py       # Testes principais (21 testes)
│   ├── test_estruturas_pt_br.py        # Testes versão PT-BR (11 testes)
│   ├── test_estruturas_c.py            # Testes estruturas C
│   └── testar_exemplos_professor.py    # Valida exemplos do professor
│
├── examples/                    # Arquivos de exemplo para análise
│   ├── c/                       # Exemplos em linguagem C
│   │   ├── exemplo_completo_c.c        # Exemplo completo com todas estruturas
│   │   ├── exemplo_simples_c.c         # Exemplo simples dos requisitos
│   │   ├── exemplo1_professor.c        # Exemplo 1 fornecido pelo professor
│   │   ├── exemplo2_professor.c        # Exemplo 2 fornecido pelo professor
│   │   └── exemplo3_professor.c        # Exemplo 3 fornecido pelo professor
│   │
│   └── ptbr/                    # Exemplos em português
│       └── exemplo_completo.ptbr       # Código em português puro
│
├── docs/                        # Documentação adicional
│   ├── TODO.md                         # Lista de tarefas do projeto
│   ├── RESULTADO_FINAL.md              # Relatório final da atividade
│   └── ORGANIZACAO_PROJETO.md          # Este documento
│
├── README.md                    # Documentação principal (ponto de entrada)
├── requirements.txt             # Dependências do projeto (ply, pytest)
├── .gitignore                   # Arquivos e pastas ignorados pelo Git
└── venv/                        # Ambiente virtual Python (não versionado)
```

## 🔄 Mudanças Realizadas

### 1. Código Fonte (`src/`)

**Antes:**
- Arquivos Python misturados na raiz do projeto

**Depois:**
- `src/analisadores/`: Contém todos os analisadores léxicos
- `src/utils/`: Contém scripts auxiliares e utilitários

### 2. Testes (`tests/`)

**Antes:**
- Arquivos de teste misturados na raiz

**Depois:**
- Todos os testes organizados em um diretório específico
- Facilita execução de testes com pytest

### 3. Exemplos (`examples/`)

**Antes:**
- Arquivos `.c` e `.ptbr` espalhados na raiz

**Depois:**
- `examples/c/`: Exemplos em linguagem C
- `examples/ptbr/`: Exemplos em português

### 4. Documentação (`docs/`)

**Antes:**
- Documentos `.md` misturados na raiz

**Depois:**
- `docs/`: Documentação adicional organizada
- `README.md` permanece na raiz (padrão de projetos)

## 🚀 Como Usar a Nova Estrutura

### Executar Analisadores

```bash
# Da raiz do projeto
python src/analisadores/estruturas_c_ptbr.py
python src/analisadores/estruturas_pt_br.py
```

### Executar Testes

```bash
# Testes individuais
python tests/test_estruturas_c_ptbr.py

# Com pytest
python -m pytest tests/ -v

# Todos os testes de uma vez
python src/utils/executar_todos_testes.py
```

### Executar Scripts Utilitários

```bash
# Analisar exemplos
python src/utils/analisar_exemplo.py
python src/utils/analisar_exemplo_simples.py
```

## 📝 Imports Atualizados

Todos os arquivos foram atualizados para referenciar os módulos nas novas localizações:

### Exemplo - Arquivo de Teste (`tests/test_estruturas_c_ptbr.py`)

```python
import sys
import os

# Adiciona o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'analisadores'))

import estruturas_c_ptbr
```

### Exemplo - Script Utilitário (`src/utils/analisar_exemplo.py`)

```python
import sys
import os

# Adiciona o diretório dos analisadores ao path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'analisadores'))

import estruturas_pt_br
```

## 🎯 Benefícios da Nova Estrutura

### 1. **Clareza**
- Fácil identificar onde cada tipo de arquivo está localizado
- Novos colaboradores entendem o projeto rapidamente

### 2. **Manutenibilidade**
- Modificações em testes não afetam código fonte
- Fácil adicionar novos analisadores ou testes

### 3. **Profissionalismo**
- Segue convenções da comunidade Python
- Estrutura similar a projetos open-source populares

### 4. **Escalabilidade**
- Preparado para crescer com novas funcionalidades
- Pode adicionar novos módulos sem bagunça

### 5. **Testabilidade**
- Testes claramente separados do código
- Facilita integração contínua (CI)

## 🔧 Arquivos Especiais

### `.gitignore`

Criado para ignorar arquivos desnecessários no controle de versão:

```gitignore
# Ambiente virtual
venv/

# Cache Python
__pycache__/
*.pyc

# PLY
parser.out
parsetab.py

# Testes
.pytest_cache/
```

### `__init__.py`

Adicionados em:
- `src/__init__.py`
- `src/analisadores/__init__.py`
- `src/utils/__init__.py`
- `tests/__init__.py`

Tornam os diretórios em pacotes Python importáveis.

## 📊 Resumo de Arquivos Movidos

| Arquivo Original | Localização Nova |
|-----------------|------------------|
| `estruturas_c_ptbr.py` | `src/analisadores/estruturas_c_ptbr.py` |
| `estruturas C.py` | `src/analisadores/estruturas_c.py` |
| `estruturas_pt_br.py` | `src/analisadores/estruturas_pt_br.py` |
| `test_estruturas_c_ptbr.py` | `tests/test_estruturas_c_ptbr.py` |
| `test_estruturas_pt_br.py` | `tests/test_estruturas_pt_br.py` |
| `test_estruturas_c.py` | `tests/test_estruturas_c.py` |
| `testar_exemplos_professor.py` | `tests/testar_exemplos_professor.py` |
| `analisar_exemplo.py` | `src/utils/analisar_exemplo.py` |
| `analisar_exemplo_simples.py` | `src/utils/analisar_exemplo_simples.py` |
| `executar_todos_testes.py` | `src/utils/executar_todos_testes.py` |
| `exemplo_completo_c.c` | `examples/c/exemplo_completo_c.c` |
| `exemplo_simples_c.c` | `examples/c/exemplo_simples_c.c` |
| `exemplo1_professor.c` | `examples/c/exemplo1_professor.c` |
| `exemplo2_professor.c` | `examples/c/exemplo2_professor.c` |
| `exemplo3_professor.c` | `examples/c/exemplo3_professor.c` |
| `exemplo_completo.ptbr` | `examples/ptbr/exemplo_completo.ptbr` |
| `TODO.md` | `docs/TODO.md` |
| `RESULTADO_FINAL.md` | `docs/RESULTADO_FINAL.md` |

## ✅ Validação da Reorganização

Para verificar se tudo está funcionando:

1. **Executar testes:**
   ```bash
   python src/utils/executar_todos_testes.py
   ```

2. **Executar analisador principal:**
   ```bash
   python src/analisadores/estruturas_c_ptbr.py
   ```

3. **Verificar pytest:**
   ```bash
   python -m pytest tests/ -v
   ```

Se todos os comandos acima funcionarem, a reorganização foi bem-sucedida! ✨

## 🎓 Conclusão

A nova estrutura do projeto oferece uma base sólida e profissional para o analisador léxico. Seguindo padrões da comunidade Python, o projeto está preparado para:

- Ser compartilhado e colaborado
- Crescer com novas funcionalidades
- Ser mantido a longo prazo
- Ser usado como referência educacional

---

**Data da reorganização:** 5 de novembro de 2025  
**Estrutura compatível com:** Python 3.x, pytest, PLY

