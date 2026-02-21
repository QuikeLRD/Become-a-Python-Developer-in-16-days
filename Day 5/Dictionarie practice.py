palabras_minuto = [{'Grado_escolar': 1, 'Requiere apoyo': 'Menos de 15',
                    'Se acerca al estandar':'De 15 a 34', 'Estandar':'De 35 a 59',
                    'Avanzado':'Mas de 60', 'numberOfDevices': 0},
                   {'Grado_escolar': 2, 'Requiere apoyo': 'Menos de 35',
                    'Se acerca al estandar':'De 35 a 59', 'Estandar':'De 60 a 84',
                    'Avanzado':'Mas de 85', 'numberOfDevices': 0},
                   {'Grado_escolar': 3, 'Requiere apoyo': 'Menos de 60',
                    'Se acerca al estandar': 'De 60 a 84', 'Estandar': 'De 85 a 99',
                    'Avanzado': 'Mas de 100', 'numberOfDevices': 0},
                   {'Grado_escolar': 4, 'Requiere apoyo': 'Menos de 85',
                    'Se acerca al estandar': 'De 86 a 99', 'Estandar': 'De 100 a 114',
                    'Avanzado': 'Mas de 115', 'numberOfDevices': 0},
                    {'Grado_escolar': 5, 'Requiere apoyo': 'Menos de 100',
                    'Se acerca al estandar':'De 100 a 114', 'Estandar':'De 115 a 124',
                    'Avanzado':'Mas de 125', 'numberOfDevices': 0},
                    {'Grado_escolar': 6, 'Requiere apoyo': 'Menos de 115',
                    'Se acerca al estandar':'De 115 a 124', 'Estandar':'De 125 a 134',
                    'Avanzado':'Mas de 135', 'numberOfDevices': 0}
                   ]

TotalCount = 10

if TotalCount > 0:
    # Verificar si todos los numberOfDevices son 0
    if all(item['numberOfDevices'] == 0 for item in palabras_minuto):
        print('No data histogram')
    else:
        # Imprimir numberOfDevices con condición
        for number_devices in palabras_minuto:
            if number_devices['numberOfDevices'] == 0:
                print('No devices with incomplete data')
            else:
                print(f'{number_devices["numberOfDevices"]} devices missed')
else:
    print("The histogram is empty because Netsense isn't sending datas correctly")
