class Contacto:
    """
    Clase que representa un contacto dentro del sistema de gestión de contactos.

    Cada contacto almacena información básica de una persona y encapsula
    sus datos para asegurar coherencia y control en su modificación.
    """

    def __init__(self, nombre: str, telefono: str, correo: str, direccion: str):
        self._nombre = nombre
        self._telefono = telefono
        self._correo = correo
        self._direccion = direccion
    
    def mostrar_contacto(self):
        return(
            f"Nombre: {self._nombre} | "
            f"Teléfono: {self._telefono} | "
            f"Correo electrónico: {self._correo} | "
            f"Dirección: {self._direccion}"
        )
    
    # Métodos de Acceso:
    def obtener_telefono(self) -> str:
        return self._telefono
    
    def obtener_nombre(self) -> str:
        return self._nombre
    
    # Actualización del contacto
    def actualizar(self, nombre: str = None, telefono: str = None, correo: str = None,
                     direccion: str = None) -> None:
        """
        Actualiza los datos del contacto.
        Solo se modifican los campos que no sean None.
        """
        if nombre is not None:
            self._nombre = nombre
        if telefono is not None:
            self._telefono = telefono
        if correo is not None:
            self._correo = correo
        if direccion is not None:
            self._direccion = direccion

class GestorContactos:
    """
    Clase que gestiona el conjunto de contactos del sistema.

    Es responsable de almacenar, organizar y administrar objetos de tipo
    Contacto, permitiendo operaciones como agregar, buscar, actualizar
    y eliminar contactos. Esta clase centraliza la lógica de gestión,
    separándola de la representación individual de cada contacto.
    """

    def __init__(self):
        self._contactos = []       # Lista de Contacto
        self._por_telefono = {}    # Diccionario: telefono : Contacto
    
    # Agregar contacto nuevo
    def agregar_contacto(self, nombre: str, telefono: str, correo: str, direccion: str):
        
        if not isinstance(nombre, str) or nombre.strip() == "":
            return "Error: el nombre debe ser texto no vacío"
        
        if not isinstance(telefono, str) or len(telefono) != 9 or not telefono.isdigit():
            return "Error: el teléfono debe ser un número de 9 dígitos"
        
        if not isinstance(correo, str) or correo.strip() == "":
            return "Error: el correo electrónico debe ser texto no vacío"
        
        if not isinstance(direccion, str) or direccion.strip() == "":
            return "Error: la dirección debe ser texto no vacío" 
        
        if telefono in self._por_telefono:
            return "Error: ya existe un contacto con ese teléfono"
        
        # Crear el contacto
        contacto = Contacto(nombre, telefono, correo, direccion)

        # Guardar
        self._contactos.append(contacto)
        self._por_telefono[telefono] = contacto

        return "Contacto agregado correctamente"
    
    # Buscar contactos
    def buscar_contacto(self, telefono: str):
        if not isinstance(telefono, str) or len(telefono) != 9 or not telefono.isdigit():
            return "Error: el teléfono de búsqueda debe ser un número de 9 dígitos"
    
        if telefono in self._por_telefono:
            return self._por_telefono[telefono]
        
        return "No existe un contacto con ese teléfono"

    # Editar contacto   
    def editar_contacto(
        self,
        telefono: str,
        nombre: str = None,
        nuevo_telefono: str = None,
        correo: str = None,
        direccion: str = None
    ):
        # Validar teléfono de búsqueda
        if not isinstance(telefono, str) or len(telefono) != 9 or not telefono.isdigit():
            return "Error: el teléfono de búsqueda debe ser un número de 9 dígitos"
        
        # Verificar existencia
        if telefono not in self._por_telefono:
            return "No existe un contacto con ese teléfono"
        
        if nuevo_telefono == telefono:
            nuevo_telefono = None

        if nombre is None and nuevo_telefono is None and correo is None and direccion is None:
            return "Error: no se ingresaron cambios para editar"

        contacto = self._por_telefono[telefono]

        # Validar solo los campos que se quieren cambiar
        if nombre is not None and (not isinstance(nombre, str) or nombre.strip() == ""):
            return "Error: el nombre debe ser texto no vacío"

        if correo is not None and (not isinstance(correo, str) or correo.strip() == ""):
            return "Error: el correo electrónico debe ser texto no vacío"

        if direccion is not None and (not isinstance(direccion, str) or direccion.strip() == ""):
            return "Error: la dirección debe ser texto no vacío"

        if nuevo_telefono is not None:
            if (not isinstance(nuevo_telefono, str) or len(nuevo_telefono) != 9 or not nuevo_telefono.isdigit()):
                return "Error: el nuevo teléfono debe ser un número de 9 dígitos"
            # Evitar duplicados si cambia el teléfono
            if nuevo_telefono != telefono and nuevo_telefono in self._por_telefono:
                return "Error: ya existe un contacto con ese nuevo teléfono"
        
        # Actualizar el objeto Contacto
        contacto.actualizar(nombre=nombre, telefono=nuevo_telefono, correo=correo, 
                            direccion=direccion)

        # Si cambió el teléfono, actualizar la clave del diccionario
        if nuevo_telefono is not None and nuevo_telefono != telefono:
            self._por_telefono.pop(telefono)
            self._por_telefono[nuevo_telefono] = contacto

        return "Contacto editado correctamente"

    # Eliminar contacto
    def eliminar_contacto(self, telefono: str):
        # Validar teléfono de búsqueda
        if not isinstance(telefono, str) or len(telefono) != 9 or not telefono.isdigit():
            return "Error: el teléfono de búsqueda debe ser un número de 9 dígitos"

        # Verificar existencia
        if telefono not in self._por_telefono:
            return "No existe un contacto con ese teléfono"

        # Obtener el contacto y eliminar del diccionario
        contacto = self._por_telefono.pop(telefono)

        # Eliminar también de la lista para mantener consistencia
        # (en la lista guardamos el objeto Contacto)
        if contacto in self._contactos:
            self._contactos.remove(contacto)

        return "Contacto eliminado correctamente"