/* Exemplo básico em C que demonstra apenas os requisitos do TODO.md */

int main() {
    // Declaração de variáveis (tipos) - REQUISITO 1
    int idade, contador;
    float peso;
    char letra;
    
    // Atribuições básicas
    idade = 18;
    peso = 70.0f;
    letra = 'A';
    
    // Estrutura condicional if - REQUISITO 2.1
    if (idade >= 18) {
        peso = 75.0f;
    }
    
    // Estrutura condicional if-else - REQUISITO 2.2
    if (peso > 70.0f) {
        letra = 'P';
    } else {
        letra = 'L';
    }
    
    // Estrutura de repetição for - REQUISITO 3.1
    for (contador = 0; contador < 5; contador++) {
        idade = idade + 1;
    }
    
    // Estrutura de repetição while - REQUISITO 3.2
    while (contador > 0) {
        contador--;
    }
    
    return 0;
}
