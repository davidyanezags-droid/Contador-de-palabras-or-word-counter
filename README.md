# Contador de Palabras - Word Counter

Un contador de palabras en Python que analiza archivos de texto y muestra estadísticas sobre las palabras más comunes.

## Características

- Cuenta el total de palabras en un archivo
- Identifica las 10 palabras más comunes
- Muestra la frecuencia de cada palabra
- Soporte para archivos con codificación UTF-8

## Requisitos

- Python 3.x
- Módulos estándar: `re`, `collections`

## Uso

1. Ejecuta el script:
```bash
python "Contador de Palabras - Word Counter.py"
```

2. Ingresa la ruta del archivo de texto que deseas analizar cuando se te solicite.

## Ejemplo

```
Enter the file route: ejemplo.txt
Total words: 150
Most common words: [('la', 10), ('el', 8), ('de', 7), ...]
la: 10
el: 8
de: 7
...
```

## Notas

- El programa convierte todo el texto a minúsculas para el conteo
- Solo cuenta palabras (caracteres alfanuméricos)
- Maneja errores si el archivo no se encuentra

