#Instructivo de ejecucion
Dado que claramente estos códigos no tienen ejecutable, les indico que cosas requieren para correr el proyecto.
Bah, conste que esto es un repositorio de código, ni siquiera merece el nombre de proyecto.

Pero ya, ¡Instrucciones! ¡Al frente y al centro he dicho!

Primero, armense un venv, porque requeriran la ayuda del camarada pip.

Asi que, para nuestros amigos de Linux debéis hacer lo siguiente usando la terminal, claro está, en la carpeta misma del código y video:

- python -m venv venv
- source venv/bin/activate

Y para salir del venv cuando terminais de probar esta mequetrefeada mezcla de líneas:

- deactivate # Para salir, no usar ahora!

Ya con el venv activo, instalaremos los requisitos básicos y necesarios con la ayuda de pip:

- pip install moviepy
- pip install opencv-python

En caso de que Numpy no se haya instalado con el segundo comando enviado al camarada pip, usaréis el siguiente:

- pip install numpy

Y listo, ya podéis correr el código ejecutando desde vuestra terminal Inicio.py con el python que uséis.

Ejemplo:

python3.py Inicio.py
