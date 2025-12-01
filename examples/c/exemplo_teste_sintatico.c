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
