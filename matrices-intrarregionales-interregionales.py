import pandas as pd
import numpy as np
from inline_sql import sql, sql_val

carpeta = "data/"
matrizLatina = pd.read_excel(carpeta + 'matrizlatina2011_compressed_0.xlsx')

A_dom_dom = sql^"""
SELECT DOMs1, DOMs2, DOMs3, DOMs4, DOMs5, DOMs6, DOMs7, DOMs8, DOMs9,
       DOMs10, DOMs11, DOMs12, DOMs13, DOMs14, DOMs15, DOMs16, DOMs17, DOMs18, DOMs19,
       DOMs20, DOMs21, DOMs22, DOMs23, DOMs24, DOMs25, DOMs26, DOMs27, DOMs28, DOMs29,
       DOMs30, DOMs31, DOMs32, DOMs33, DOMs34, DOMs35, DOMs36, DOMs37, DOMs38, DOMs39,
       DOMs40, Output
FROM matrizLatina 
WHERE Country_iso3 = 'DOM';

           """
#%%

A_dom_nic = sql^"""
SELECT NICs1, NICs2, NICs3, NICs4, NICs5, NICs6, NICs7, NICs8, NICS9,
       NICs10, NICs11, NICs12, NICs13, NICs14, NICs15, NICs16, NICs17, NICs18, NICs19,
       NICs20, NICs21, NICs22, NICs23, NICs24, NICs25, NICs26, NICs27, NICs28, NICs29,
       NICs30, NICs31, NICs32, NICs33, NICs34, NICs35, NICs36, NICs37, NICs38, NICs39,
       NICs40, Output
FROM matrizLatina 
WHERE Country_iso3 = 'DOM';
           """

#%%

A_nic_nic = sql^"""
SELECT NICs1, NICs2, NICs3, NICs4, NICs5, NICs6, NICs7, NICs8, NICS9,
       NICs10, NICs11, NICs12, NICs13, NICs14, NICs15, NICs16, NICs17, NICs18, NICs19,
       NICs20, NICs21, NICs22, NICs23, NICs24, NICs25, NICs26, NICs27, NICs28, NICs29,
       NICs30, NICs31, NICs32, NICs33, NICs34, NICs35, NICs36, NICs37, NICs38, NICs39,
       NICs40, Output
FROM matrizLatina 
WHERE Country_iso3 = 'NIC';
           """
           
#%%

A_nic_dom = sql^"""
SELECT DOMs1, DOMs2, DOMs3, DOMs4, DOMs5, DOMs6, DOMs7, DOMs8, DOMs9,
       DOMs10, DOMs11, DOMs12, DOMs13, DOMs14, DOMs15, DOMs16, DOMs17, DOMs18, DOMs19,
       DOMs20, DOMs21, DOMs22, DOMs23, DOMs24, DOMs25, DOMs26, DOMs27, DOMs28, DOMs29,
       DOMs30, DOMs31, DOMs32, DOMs33, DOMs34, DOMs35, DOMs36, DOMs37, DOMs38, DOMs39,
       DOMs40, Output
FROM matrizLatina 
WHERE Country_iso3 = 'NIC';
           """

#%%
"""EJERCICIO 7"""


# Ahora que ya tengo cargados los DataFrames: A_dom_dom, A_dom_nic, A_nic_nic, A_nic_dom calculo sus coeficientes tecnicos:
# 1. Agarro la columna "Output" de cada DataFrame (última columna, índice 40)
p_dom = A_dom_dom['Output']
p_nic = A_nic_nic['Output']

# 2. Elimino la columna "Output" de cada DataFrame de flujos para trabajar solo con los flujos de los sectores
Z_dom_dom_rr = A_dom_dom.drop(columns=['Output'])
Z_dom_nic_rs = A_dom_nic.drop(columns=['Output'])
Z_nic_nic_ss = A_nic_nic.drop(columns=['Output'])
Z_nic_dom_sr = A_nic_dom.drop(columns=['Output'])

# 3. Calculo los coeficientes técnicos para cada matriz:
"""
OBSERVACION:
- Para las matrices intra-regionales (A_dom_dom y A_nic_nic), cada fila (sector) se divide por su propio total producido.
- Para las matrices inter-regionales (A_dom_nic y A_nic_dom), cada fila de una región se divide por el total producido en la 
región de destino (por ejemplo, los flujos de DOM hacia NIC se dividen por el total producido en NIC).
"""
# a) Coeficientes intra-regionales (DOM -> DOM)
A_dom_dom_coefs_rr = Z_dom_dom_rr.div(p_dom, axis=0)  # axis=0 para dividir cada fila por su total producido

# b) Coeficientes intra-regionales (NIC -> NIC)
A_nic_nic_coefs_ss = Z_nic_nic_ss.div(p_nic, axis=0)  # axis=0 para dividir cada fila por su total producido

# c) Coeficientes inter-regionales (DOM -> NIC)
A_dom_nic_coefs_rs = Z_dom_nic_rs.div(p_nic, axis=0)  # Dividir cada fila de DOM por el total producido de NIC

# d) Coeficientes inter-regionales (NIC -> DOM)
A_nic_dom_coefs_sr = Z_nic_dom_sr.div(p_dom, axis=0)  # Dividir cada fila de NIC por el total producido de DOM

"""
Reemplazo NaN por 0 en todas las matrices de coeficientes porque al hacer la division por la matriz de produccion 
total (p_dom y p_nic, las cuales serian el output de cada pais) resultaba en division 0/0 generando como valor NaN.
"""
A_dom_dom_coefs_rr.fillna(0, inplace=True)
A_dom_nic_coefs_rs.fillna(0, inplace=True)
A_nic_nic_coefs_ss.fillna(0, inplace=True)
A_nic_dom_coefs_sr.fillna(0, inplace=True)

#%%
#genero la matriz de insumo-producto:
    
# Concateno horizontalmente la parte superior (DOM -> DOM y DOM -> NIC)
columna_primera = pd.concat([A_dom_dom_coefs_rr, A_dom_nic_coefs_rs], axis=1)  # Parte superior (DOM)

# Concateno horizontalmente la parte inferior (NIC -> DOM y NIC -> NIC)
columna_segunda = pd.concat([A_nic_dom_coefs_sr, A_nic_nic_coefs_ss], axis=1)  # Parte inferior (NIC)


#Es decir mi matriz va a ser de la forma:
    
#    Matriz_insumo_producto = | A_dom_dom_coefs     A_nic_dom_coefs |
#                             | A_dom_nic_coefs     A_nic_nic_coefs |


# Concateno verticalmente las dos partes para formar la matriz completa
A_Matriz_insumo_producto = pd.concat([columna_primera, columna_segunda], axis=0)  # Concatenación vertical


#%%
#simulacion de shock sobre el sector de DOM
#comienzo generando una copia a los sectores que les voy a generar el shock
dom_dom_shock = A_dom_dom_coefs_rr.copy()
dom_nic_shock = A_dom_nic_coefs_rs.copy()
print(dom_dom_shock.index)  #los indices son numericos entocnes uso 'iloc[indice]'

#aplico el shock:
dom_dom_shock.iloc[4]*=0.90
dom_dom_shock.iloc[5]*=1.033
dom_dom_shock.iloc[6]*=1.033
dom_dom_shock.iloc[7]*=1.033

dom_nic_shock.iloc[4]*=0.90
dom_nic_shock.iloc[5]*=1.033
dom_nic_shock.iloc[6]*=1.033
dom_nic_shock.iloc[7]*=1.033
#%%

print(A_dom_dom_coefs_rr == dom_dom_shock)
print()
print(A_dom_nic_coefs_rs == dom_nic_shock)





