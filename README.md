# Matriz Insumo-Producto (modelo de Leontief)
Implementación del modelo insumo-producto de Wassily Leontief en Python. El modelo divide la economía en sectores: cada uno produce un bien y, para hacerlo, necesita insumos de todos los sectores, incluido él mismo. La producción de cada sector se destina a la demanda interna (insumos que consumen los propios sectores) y a la demanda externa:

$$p = A\,p + d \quad\Rightarrow\quad p = (I-A)^{-1}d$$

donde $A$ es la matriz de coeficientes técnicos, $p$ la producción de cada sector y $d$ la demanda externa.

## Qué se hizo
- Análisis de existencia y unicidad de la solución de $(I-A)p = d$ según $(I-A)$ sea o no invertible.
- Implementación propia de la factorización LU, la inversa a partir de LU y la matriz de permutación (pivoteo parcial).
- Cálculo de coeficientes técnicos $A = ZP^{-1}$ y de la inversa de Leontief para una economía de 3 sectores.
- Análisis de un caso inviable: un sector que usa más insumos de los que produce da producciones negativas.
- Efecto de un cambio en la demanda de un sector sobre la producción de toda la economía.
- Construcción de la matriz de coeficientes técnicos de dos regiones (República Dominicana y Nicaragua) con datos reales de CEPAL, separada en bloques intra- e interregionales.

## Contenido del repositorio
- `modelo_insumo_producto.ipynb`: notebook con el análisis completo.
- `funciones.py`: funciones de factorización LU, inversa y permutación.
- `data/`: matriz insumo-producto latinoamericana (CEPAL).

## Herramientas
Python (pandas, numpy, scipy), Jupyter Notebook.

## Datos
Matriz Insumo-Producto Latinoamericana 2011 (preliminar), CEPAL: 40 sectores, 18 países. Los datos son públicos y se incluyen en `data/` para poder correr el notebook sin descargas adicionales. Fuente: [CEPAL](https://www.cepal.org/es/eventos/matrices-insumo-producto-como-herramienta-politicas-comerciales-industriales-america-latina).

## Cómo correrlo
1. Instalar las librerías: `pip install pandas numpy scipy openpyxl jupyter`
2. Abrir `modelo_insumo_producto.ipynb` en Jupyter y ejecutar todas las celdas.

## Resultados
- **Economía de 3 sectores:** todas las columnas de $A$ suman menos de 1 (0.6, 0.8 y 0.7) y la inversa de Leontief tiene todas sus entradas no negativas: es una economía productiva.
- **Caso inviable:** si un sector necesita más insumos de los que produce, la solución de $p = (I-A)^{-1}d$ da producciones negativas, por lo que la demanda pedida no puede abastecerse.
- **Efecto de un cambio en la demanda:** como el modelo es lineal, $\Delta p = (I-A)^{-1}\Delta d$; un aumento de una unidad en la demanda de un sector equivale a la columna correspondiente de $(I-A)^{-1}$.
- **Datos reales (República Dominicana y Nicaragua):** la matriz de coeficientes técnicos de 80 sectores tiene como máximo una suma de columnas de 0.64 y radio espectral $\rho(A) \approx 0.27 < 1$, consistente con una economía productiva.

## Contexto
Proyecto basado en un trabajo práctico de Álgebra Lineal Computacional (FCEN-UBA).