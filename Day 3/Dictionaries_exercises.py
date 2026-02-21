palabras_minuto = [{'Grado_escolar': 1, 'Requiere apoyo': 'Menos de 15',
                    'Se acerca al estandar':'De 15 a 34', 'Estandar':'De 35 a 59',
                    'Avanzado':'Mas de 60'},
                   {'Grado_escolar': 2, 'Requiere apoyo': 'Menos de 35',
                    'Se acerca al estandar':'De 35 a 59', 'Estandar':'De 60 a 84',
                    'Avanzado':'Mas de 85'},
                   {'Grado_escolar': 3, 'Requiere apoyo': 'Menos de 60',
                    'Se acerca al estandar': 'De 60 a 84', 'Estandar': 'De 85 a 99',
                    'Avanzado': 'Mas de 100'},
                   {'Grado_escolar': 4, 'Requiere apoyo': 'Menos de 85',
                    'Se acerca al estandar': 'De 86 a 99', 'Estandar': 'De 100 a 114',
                    'Avanzado': 'Mas de 115'},
                    {'Grado_escolar': 5, 'Requiere apoyo': 'Menos de 100',
                    'Se acerca al estandar':'De 100 a 114', 'Estandar':'De 115 a 124',
                    'Avanzado':'Mas de 125'},
                    {'Grado_escolar': 6, 'Requiere apoyo': 'Menos de 115',
                    'Se acerca al estandar':'De 115 a 124', 'Estandar':'De 125 a 134',
                    'Avanzado':'Mas de 135'}
                   ]

#print(palabras_minuto)
print("Grado        | Requiere apoyo")
print("------------ | ------------")
for grado in palabras_minuto:
    print(f'{grado['Grado_escolar']: <9}| {grado['Requiere apoyo']}')
